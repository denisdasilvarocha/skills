#!/usr/bin/env python3
"""Create a new skill directory with a SKILL.md starter."""

import argparse
import re
import sys
from pathlib import Path

MAX_SKILL_NAME_LENGTH = 64
RESOURCES = ("scripts", "references", "assets")

SKILL_TEMPLATE = """---
name: {name}
description: TODO - Use before the agent's first concrete action this skill covers.
---

# {title}

[TODO: Outcome in one sentence.]

[TODO: Task-specific guidance the agent needs.]

## Report

[TODO: What to return at the end, or delete this section.]
"""


def parse_resources(value):
    resources = [item.strip() for item in value.split(",") if item.strip()]
    unknown = sorted(set(resources) - set(RESOURCES))
    if unknown:
        raise argparse.ArgumentTypeError(
            f"unknown: {', '.join(unknown)}; allowed: {', '.join(RESOURCES)}"
        )
    return resources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_name", help="normalized to hyphen-case")
    parser.add_argument("--path", required=True, help="skills directory")
    parser.add_argument(
        "--resources",
        type=parse_resources,
        default=[],
        help="comma-separated: scripts,references,assets",
    )
    args = parser.parse_args()

    name = re.sub(r"[^a-z0-9]+", "-", args.skill_name.lower()).strip("-")
    if not name or len(name) > MAX_SKILL_NAME_LENGTH:
        parser.error(f"skill name needs 1-{MAX_SKILL_NAME_LENGTH} letters or digits")

    skill_dir = Path(args.path).resolve() / name
    if skill_dir.exists():
        sys.exit(f"Skill directory already exists: {skill_dir}")

    skill_dir.mkdir(parents=True)
    title = name.replace("-", " ").title()
    (skill_dir / "SKILL.md").write_text(
        SKILL_TEMPLATE.format(name=name, title=title), encoding="utf-8"
    )
    for resource in args.resources:
        (skill_dir / resource).mkdir(exist_ok=True)

    print(f"Created {skill_dir}")


if __name__ == "__main__":
    main()
