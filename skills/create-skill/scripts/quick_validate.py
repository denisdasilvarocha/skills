#!/usr/bin/env python3
"""
Quick validation script for skills - minimal version
"""

import re
import sys
from pathlib import Path

import yaml

MAX_SKILL_NAME_LENGTH = 64


def validate_skill(skill_path):
    """Basic validation of a skill"""
    skill_path = Path(skill_path)

    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "SKILL.md not found"

    content = skill_md.read_text(encoding="utf-8")
    if not content.startswith("---"):
        return False, "No YAML frontmatter found"

    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return False, "Invalid frontmatter format"

    frontmatter_text = match.group(1)

    try:
        frontmatter = yaml.safe_load(frontmatter_text)
        if not isinstance(frontmatter, dict):
            return False, "Frontmatter must be a YAML dictionary"
    except yaml.YAMLError as e:
        return False, f"Invalid YAML in frontmatter: {e}"

    allowed_properties = {
        "name",
        "description",
        "license",
        "compatibility",
        "allowed-tools",
        "metadata",
        "argument-hint",
        "disable-model-invocation",
        "user-invocable",
        "model",
        "effort",
        "hidden",
    }

    unexpected_keys = set(frontmatter.keys()) - allowed_properties
    if unexpected_keys:
        allowed = ", ".join(sorted(allowed_properties))
        unexpected = ", ".join(sorted(unexpected_keys))
        return (
            False,
            f"Unexpected key(s) in SKILL.md frontmatter: {unexpected}. Allowed properties are: {allowed}",
        )

    if "name" not in frontmatter:
        return False, "Missing 'name' in frontmatter"
    if "description" not in frontmatter:
        return False, "Missing 'description' in frontmatter"

    name = frontmatter.get("name", "")
    if not isinstance(name, str):
        return False, f"Name must be a string, got {type(name).__name__}"
    name = name.strip()
    if name:
        if not re.match(r"^[a-z0-9-]+$", name):
            return (
                False,
                f"Name '{name}' should be hyphen-case (lowercase letters, digits, and hyphens only)",
            )
        if name.startswith("-") or name.endswith("-") or "--" in name:
            return (
                False,
                f"Name '{name}' cannot start/end with hyphen or contain consecutive hyphens",
            )
        if len(name) > MAX_SKILL_NAME_LENGTH:
            return (
                False,
                f"Name is too long ({len(name)} characters). "
                f"Maximum is {MAX_SKILL_NAME_LENGTH} characters.",
            )

    description = frontmatter.get("description", "")
    if not isinstance(description, str):
        return False, f"Description must be a string, got {type(description).__name__}"
    description = description.strip()
    if description.startswith(("TODO -", "[TODO:")):
        return False, "Description contains an unfinished TODO placeholder"
    if description:
        if "<" in description or ">" in description:
            return False, "Description cannot contain angle brackets (< or >)"
        if len(description) > 1024:
            return (
                False,
                f"Description is too long ({len(description)} characters). Maximum is 1024 characters.",
            )

    if skill_path.resolve().name != name:
        return (
            False,
            f"Name '{name}' does not match its folder '{skill_path.resolve().name}'",
        )

    body = content[match.end() :]
    if any(
        re.fullmatch(r"[ ]{0,3}\[TODO:[^\n]*\][ \t]*", line)
        for line in unfenced_lines(body)
    ):
        return False, "Skill instructions contain an unfinished TODO placeholder"

    for document in sorted(skill_path.rglob("*.md")):
        for target in relative_links(document.read_text(encoding="utf-8")):
            if not (document.parent / target).exists():
                return (
                    False,
                    f"Broken link in {document.relative_to(skill_path)}: {target}",
                )

    return True, "Skill is valid!"


def unfenced_lines(text):
    """Yield the lines outside fenced code blocks"""
    fence_marker = None
    fence_length = 0
    for line in text.splitlines():
        fence = re.match(r"^[ \t]*(?:(?:[-+*]|\d+[.)])[ \t]+)?(`{3,}|~{3,})(.*)$", line)
        if fence:
            marker = fence.group(1)
            if fence_marker is None:
                fence_marker = marker[0]
                fence_length = len(marker)
            elif (
                marker[0] == fence_marker
                and len(marker) >= fence_length
                and not fence.group(2).strip()
            ):
                fence_marker = None
                fence_length = 0
        elif fence_marker is None:
            yield line


def relative_links(text):
    """Yield the file part of relative Markdown links outside code"""
    for line in unfenced_lines(text):
        prose = re.sub(r"(`+).+?\1", "", line)
        for target in re.findall(r"\]\(([^)\s]+)[^)]*\)", prose):
            path = target.split("#")[0]
            if path and not re.match(r"[a-z][a-z0-9+.-]*:|/", path, re.IGNORECASE):
                yield path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 quick_validate.py <skill_directory>...")
        sys.exit(1)

    failed = False
    for directory in sys.argv[1:]:
        valid, message = validate_skill(directory)
        print(f"{directory}: {message}")
        failed = failed or not valid
    sys.exit(1 if failed else 0)
