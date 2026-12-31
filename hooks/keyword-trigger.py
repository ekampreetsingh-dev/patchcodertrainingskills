#!/usr/bin/env python3
"""
UserPromptSubmit hook for Ultimate-AI-Agent-Skills (NingX-EnggTeam style).
Reads the user prompt from stdin (JSON {"prompt": "..."} or plain text),
matches against references/keyword-triggers.json, and injects ONLY the
relevant playbook, role, extracted directory, rules, and QA checklist paths.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_prompt() -> str:
    raw = sys.stdin.read().strip()
    if not raw:
        return ""
    try:
        payload = json.loads(raw)
        if isinstance(payload, dict):
            return str(payload.get("prompt") or payload.get("message") or payload.get("input") or "")
    except json.JSONDecodeError:
        pass
    return raw


def normalize(text: str) -> str:
    return re.sub(r"[-_]+", " ", text.lower())


def match_categories(prompt: str, data: dict) -> list[dict]:
    norm = normalize(prompt)
    matched = []
    for cat in data.get("categories", []):
        hits = []
        for kw in cat.get("keywords", []):
            k_norm = normalize(kw)
            pattern = r"(?<![a-z0-9])" + re.escape(k_norm) + r"s?(?![a-z0-9])"
            if re.search(pattern, norm):
                hits.append(kw)
        if hits:
            matched.append((cat, hits[:4]))
    return matched


def main() -> None:
    prompt = load_prompt()
    if not prompt:
        return
    triggers_path = ROOT / "references" / "keyword-triggers.json"
    if not triggers_path.is_file():
        return
    data = json.loads(triggers_path.read_text(encoding="utf-8"))
    matches = match_categories(prompt, data)
    if not matches:
        return

    lines = ["[Ultimate-AI-Agent-Skills Keyword Trigger] Load these files before acting:"]
    for cat, hits in matches[:3]:
        lines.append(
            f"- {cat['id']} (matched: {', '.join(hits)})\n"
            f"    playbook:  {cat['playbook']}\n"
            f"    extracted: {cat['extracted_dir']}/\n"
            f"    checklist: {cat['checklist']}\n"
            f"    rules:     {', '.join(cat['rules'])}"
        )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
