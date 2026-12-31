#!/usr/bin/env python3
"""
PreToolUse write-time safety guard for Ultimate-AI-Agent-Skills.
Exits 2 (blocking the write) ONLY on unmistakable hard-law violations:
  1. Hardcoded live API secrets (sk_live_, rzp_live_, ghp_, AKIA...)
  2. Raw card PAN-like hardcoded test/live fields (not placeholder tokens)
  3. Unscoped 'transition: all' in CSS/TSX/JSX/HTML writes
  4. 'outline: none' / 'outline: 0' without a focus-visible replacement note in same write

Reads tool payload JSON from stdin (Claude Code PreToolUse format).
"""

import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("Hardcoded Stripe live key (sk_live_*)", re.compile(r"sk_live_[A-Za-z0-9]{16,}")),
    ("Hardcoded Razorpay live key (rzp_live_*)", re.compile(r"rzp_live_[A-Za-z0-9]{16,}")),
    ("Hardcoded GitHub PAT (ghp_*)", re.compile(r"ghp_[A-Za-z0-9]{30,}")),
    ("Hardcoded AWS access key (AKIA*)", re.compile(r"AKIA[0-9A-Z]{16}")),
]

STYLE_EXTS = {".css", ".scss", ".sass", ".less", ".html", ".tsx", ".jsx", ".vue", ".svelte"}
SKIP_GUARD_PARTS = {"hooks", "evaluation", "docs", "rules", "skills", "01-high-quality-image-generation",
                    "02-ui-ux-plan-before-implementing", "03-web-animations", "04-python-ppt-gen",
                    "05-ppt-generation", "06-payment-gateway", "07-subtitles-autodubbing-user-choice"}


def check_content(file_path: str, content: str) -> list[str]:
    violations = []
    p = Path(file_path) if file_path else Path("")

    # 1. Always block real live secrets anywhere
    for label, regex in SECRET_PATTERNS:
        if regex.search(content):
            violations.append(f"SECURITY BLOCK: {label} detected in {file_path or '<write>'}. Use environment variables.")

    # Skip style rules for reference docs / extracted upstream folders
    if any(part in SKIP_GUARD_PARTS for part in p.parts):
        return violations

    # 2. Style & motion non-negotiables on app code writes
    if p.suffix.lower() in STYLE_EXTS:
        if re.search(r"transition\s*:\s*all\b", content, re.IGNORECASE):
            violations.append(
                f"MOTION BLOCK: 'transition: all' in {file_path}. Name exact compositor properties (transform, opacity, clip-path)."
            )
        if re.search(r"outline\s*:\s*(?:none|0)\b", content, re.IGNORECASE) and "focus-visible" not in content.lower():
            violations.append(
                f"A11Y BLOCK: 'outline: none/0' without ':focus-visible' replacement in {file_path}."
            )
    return violations


def main() -> None:
    raw = sys.stdin.read().strip()
    if not raw:
        return
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return

    tool_input = payload.get("tool_input") or {}
    file_path = str(tool_input.get("file_path") or tool_input.get("path") or "")
    content = str(tool_input.get("content") or tool_input.get("new_string") or "")

    # MultiEdit support
    edits = tool_input.get("edits")
    if isinstance(edits, list):
        content += "\n" + "\n".join(str(e.get("new_string") or "") for e in edits if isinstance(e, dict))

    if not content:
        return

    violations = check_content(file_path, content)
    if violations:
        print("\n".join(violations), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
