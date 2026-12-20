"""UserPromptSubmit hook for Claude Code: remind Claude of the consulting standing rules each turn.

Reads rules/rules/standing-rules.md in this plugin and returns it as extra context for the turn. It
reads one file, sends nothing anywhere, and stays silent if anything is unexpected. Set
CONSULTING_STANDING_RULES=off to disable it.
"""
import json
import os
import sys


def main():
    if os.environ.get("CONSULTING_STANDING_RULES", "").lower() == "off":
        return 0
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "rules", "standing-rules.md")
    try:
        with open(path, encoding="utf-8") as handle:
            rules = handle.read().strip()
    except OSError:
        return 0
    if not rules:
        return 0
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                             "additionalContext": rules}}))
    return 0


if __name__ == "__main__":
    if "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    sys.exit(main())
