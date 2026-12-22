"""Stop hook for Claude Code: show measured context size, skills and subagents after each answer.

Reads the hook input (JSON) on stdin and the session log it points to. It only reads, sends
nothing anywhere, and stays silent if anything is unexpected. Set CONSULTING_RUN_REPORT=off to
disable. The session log format is internal to Claude Code and can change between versions.
"""
import argparse
import json
import os
import re
import sys

# Published context windows by model ID prefix. Unknown models get no window shown.
WINDOWS = [
    ("claude-haiku-4-5", 200_000),
    ("claude-haiku-5-5", 1_000_000),
    ("claude-sonnet-5", 1_000_000),
    ("claude-opus-5", 1_000_000),
    ("claude-fable-5", 1_000_000),
]
COMMAND = re.compile(r"<command-name>/?([\w-]+:[\w-]+)</command-name>")


def short(tokens):
    return f"{tokens / 1000:.0f}k" if tokens >= 1000 else str(tokens)


def read_log(path):
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict):
                yield entry


def summarise(path):
    context, model, skills, helpers, seen, turns = 0, "", [], [], set(), 0
    for entry in read_log(path):
        if entry.get("isSidechain"):
            continue
        message = entry.get("message")
        if not isinstance(message, dict):
            continue
        content = message.get("content")
        if entry.get("type") == "user" and isinstance(content, str):
            skills += COMMAND.findall(content)
            turns += 1
        if entry.get("type") != "assistant":
            continue
        usage = message.get("usage") or {}
        total = sum(usage.get(key) or 0 for key in (
            "input_tokens", "cache_creation_input_tokens",
            "cache_read_input_tokens", "output_tokens"))
        if total:
            context, model = total, message.get("model") or model
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            if block.get("id") in seen:
                continue
            seen.add(block.get("id"))
            data = block.get("input") or {}
            if block.get("name") == "Skill" and data.get("skill"):
                skills.append(str(data["skill"]))
            elif block.get("name") in ("Agent", "Task"):
                label = str(data.get("description") or data.get("subagent_type") or "helper")
                if data.get("model"):
                    label += f" [{data['model']}]"
                helpers.append(label)
    return context, model, list(dict.fromkeys(skills)), helpers, turns


def report(path):
    context, model, skills, helpers, turns = summarise(path)
    if not context:
        return ""
    window = next((size for prefix, size in WINDOWS if model.startswith(prefix)), 0)
    used = f"context ~{short(context)} tokens"
    if window:
        used += f" of {short(window)} ({100 * context / window:.0f}%)"
    lines = [f"Run report: {model} | {used}",
             f"Skills this session: {', '.join(skills) or 'none'}",
             f"Subagents this session: {len(helpers)}" + (f" ({'; '.join(helpers[-5:])})" if helpers else ""),
             "Improve: /consulting-companion:review-answer | Detail: /context"]
    if turns >= 4 and turns % 4 == 0:
        lines.append('Rules slipping? Say "full mode" to bring the plan, alternatives and second view back.')
    if window and context / window > 0.6:
        lines.append("Context is filling up: consider /compact, or /clear for a new subject.")
    return "\n".join(lines)


def main():
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    if os.environ.get("CONSULTING_RUN_REPORT", "").lower() == "off":
        return
    try:
        hook = json.load(sys.stdin)
        text = report(hook["transcript_path"])
    except Exception:  # a status line must never break the session
        return
    if text:
        print(json.dumps({"systemMessage": text}))


if __name__ == "__main__":
    main()
