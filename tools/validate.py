"""Structural check of plugins/*/skills/ against docs/authoring-standard.md.

Usage: python tools/validate.py
Exit code 1 if any problem is found. Checks form only, never quality.
"""
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # strict YAML parsing matters: a broken frontmatter never loads
    sys.exit("PyYAML is required: python -m pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ["## Inputs", "## Steps", "## Output format", "## Quality checks", "## Common failures"]


def outside_fences(body):
    out, fenced = [], False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            out.append(line.rstrip())
    return out


def check(folder):
    slug = folder.name
    path = folder / "SKILL.md"
    if not path.is_file():
        return ["missing SKILL.md"]
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        return ["no frontmatter"]
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as err:
        return [f"invalid YAML: {str(err).splitlines()[0]}"]
    problems = []
    if not isinstance(meta, dict) or set(meta) != {"name", "description"}:
        return ["frontmatter keys must be exactly name and description"]
    if meta["name"] != slug:
        problems.append(f"name '{meta['name']}' differs from folder")
    desc = str(meta["description"])
    if not 250 <= len(desc) <= 600:
        problems.append(f"description is {len(desc)} characters (250-600)")
    if "<" in desc or ">" in desc:
        problems.append("description contains < or >")
    if "use when" not in desc.lower():
        problems.append("description has no 'Use when'")
    if "not for" not in desc.lower():
        problems.append("description has no 'Not for'")
    body = match.group(2).strip()
    count = len(body.splitlines())
    if not 50 <= count <= 130:
        problems.append(f"body is {count} lines (50-130)")
    headings = [line for line in outside_fences(body) if line.startswith("## ")]
    found = [h for h in headings if h in SECTIONS]
    if found != SECTIONS:
        problems.append(f"sections wrong or out of order: {found}")
    if "- [ ]" not in body:
        problems.append("no checkbox quality checks")
    if re.search(r"mckinsey", text.replace("GE-McKinsey", ""), re.I):
        problems.append("names McKinsey")
    if re.search(r"\.\./|skills/[a-z-]+/SKILL\.md", body):
        problems.append("references another skill's files")
    for script in sorted(path.parent.glob("scripts/*.py")):
        run = subprocess.run([sys.executable, "-B", str(script), "--help"],
                             capture_output=True, timeout=30)
        if run.returncode != 0:
            problems.append(f"{script.name} --help fails")
        if f"{script.name}" not in text:
            problems.append(f"{script.name} is never mentioned in SKILL.md")
    return problems


def main():
    folders = sorted(ROOT.glob("plugins/*/skills/*"), key=lambda p: p.name)
    names = [p.name for p in folders]
    duplicates = sorted({n for n in names if names.count(n) > 1})
    bad = 0
    for folder in folders:
        problems = check(folder)
        if problems:
            bad += 1
            print(f"{folder.name}: " + "; ".join(problems))
    if duplicates:
        print("duplicate skill names:", ", ".join(duplicates))
    missing = []
    guide = (ROOT / "plugins/consulting-companion/skills/which-skill/SKILL.md").read_text(encoding="utf-8")
    skill_map = (ROOT / "docs/skill-map.md").read_text(encoding="utf-8")
    for name in names:
        if name not in skill_map:
            missing.append(f"{name} (docs/skill-map.md)")
        if name != "which-skill" and name not in guide:
            missing.append(f"{name} (which-skill guide)")
    rules = (ROOT / "plugins/consulting-companion/rules/standing-rules.md").read_text(encoding="utf-8")
    doc = (ROOT / "docs/standing-instructions.md").read_text(encoding="utf-8")
    for line in rules.splitlines():
        if line.startswith("Modes.") and line not in doc:
            missing.append("modes line differs in docs/standing-instructions.md")
        if line[:2] in ("2.", "3.", "4.", "5.", "6.", "7.") and line not in doc:
            missing.append("rule text differs in docs/standing-instructions.md")
    if missing:
        print("skills missing from the maps:", ", ".join(missing))
    print(f"{len(folders) - bad}/{len(folders)} skills pass the format check")
    return 1 if bad or duplicates or missing or not folders else 0


if __name__ == "__main__":
    sys.exit(main())
