#!/usr/bin/env python3
"""
SessionStart hook for Ultimate-AI-Agent-Skills (NingX-EnggTeam style).
Prints a compact roster of the 7 specialist roles, hard non-negotiables,
and progressive-disclosure routing instructions at session start.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    triggers_path = ROOT / "references" / "keyword-triggers.json"
    if not triggers_path.is_file():
        return
    data = json.loads(triggers_path.read_text(encoding="utf-8"))
    lines = [
        "[Ultimate-AI-Agent-Skills] Active (v1.0.0) — Read AGENTS.md before non-trivial tasks.",
        "Progressive disclosure: load ONLY 1-2 matching skills/0X-*.md playbooks; never dump all 3,908 extracted files.",
        "Roles & routing:",
    ]
    for cat in data["categories"]:
        role = Path(cat["role"]).stem
        lines.append(
            f"  - {cat['id']} | role={role} | playbook={cat['playbook']} | extracted={cat['extracted_dir']}/"
        )
    lines.append(
        "Hard gates: UI/UX plan-first (no code before approval) | Payment HMAC/idempotency/human-confirm | "
        "Dubbing voice consent & NC weight flags (CC-BY-NC-4.0 / CPML) | 60fps & prefers-reduced-motion."
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main()
