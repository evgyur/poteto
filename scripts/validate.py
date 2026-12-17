#!/usr/bin/env python3
"""Deterministic contract validator for the /poteto skill."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"
MAX_ROOT_BYTES = 7500
MAX_DESCRIPTION_CHARS = 60

REQUIRED_NEEDLES = [
    "name: poteto",
    "command: /poteto",
    "Restates code or types",
    "Mechanically enforceable",
    "Irreducible judgment call",
    "Enforce before deleting",
    "Pre-register the prune rule",
    "Audit transcripts for leaks",
    "Grade blinded artifacts only",
    "references/source-prompt.md",
    "references/ablation-protocol.md",
]

FORBIDDEN_SUBSTRINGS = [
    "/home/",
    "/Users/",
    "/profiles/",
    "@gmail.com",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}
    fm: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def validate_text(skill_dir: Path, root_text: str) -> list[str]:
    errors: list[str] = []
    fm = parse_frontmatter(root_text)
    if fm.get("name") != "poteto":
        errors.append("frontmatter name must be 'poteto'")
    desc = fm.get("description", "")
    if not desc:
        errors.append("frontmatter description is missing")
    else:
        if len(desc) > MAX_DESCRIPTION_CHARS:
            errors.append(
                f"description length {len(desc)} exceeds {MAX_DESCRIPTION_CHARS}"
            )
        if not desc.endswith("."):
            errors.append("description must end with a period")

    root_bytes = len(root_text.encode("utf-8"))
    if root_bytes > MAX_ROOT_BYTES:
        errors.append(f"SKILL.md size {root_bytes}B exceeds {MAX_ROOT_BYTES}B")

    for needle in REQUIRED_NEEDLES:
        if needle not in root_text:
            errors.append(f"missing required contract needle: {needle}")

    for bad in FORBIDDEN_SUBSTRINGS:
        if bad in root_text:
            errors.append(f"forbidden private path substring in SKILL.md: {bad}")

    for raw_target in LINK_RE.findall(root_text):
        if raw_target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        rel = raw_target.split("#", 1)[0]
        target = (skill_dir / rel).resolve()
        try:
            target.relative_to(skill_dir.resolve())
        except ValueError:
            errors.append(f"linked file escapes skill dir: {raw_target}")
            continue
        if not target.is_file():
            errors.append(f"missing linked file: {rel}")

    for ref_file in sorted((skill_dir / "references").glob("*.md")):
        ref_text = ref_file.read_text(encoding="utf-8")
        for bad in FORBIDDEN_SUBSTRINGS:
            if bad in ref_text:
                errors.append(
                    f"forbidden private path substring in {ref_file.name}: {bad}"
                )

    return errors


def run_self_test() -> int:
    root_text = SKILL_MD.read_text(encoding="utf-8")
    errors = validate_text(SKILL_DIR, root_text)
    if errors:
        print("FAIL baseline:", errors)
        return 1

    # Negative tests: removing any required needle must fail validation.
    for needle in REQUIRED_NEEDLES:
        mutated = root_text.replace(needle, "")
        mut_errors = validate_text(SKILL_DIR, mutated)
        if not mut_errors:
            print(f"FAIL negative test: removing {needle!r} was not caught")
            return 1

    # Negative test: oversized description must fail.
    bad_desc = root_text.replace(
        parse_frontmatter(root_text)["description"],
        "Use for /poteto instruction audits and blinded ablations with way too many extra words.",
    )
    if not validate_text(SKILL_DIR, bad_desc):
        print("FAIL negative test: oversized description was not caught")
        return 1

    print(
        f"OK: poteto SKILL.md ({len(root_text.encode('utf-8'))}B), "
        f"{len(REQUIRED_NEEDLES)} required contracts + negative tests passed."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate /poteto skill.")
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run baseline validation plus negative contract tests.",
    )
    args = parser.parse_args()
    if args.self_test:
        return run_self_test()
    root_text = SKILL_MD.read_text(encoding="utf-8")
    errors = validate_text(SKILL_DIR, root_text)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: poteto SKILL.md ({len(root_text.encode('utf-8'))}B)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
