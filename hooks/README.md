# Hooks — Automated Routing & Write-Time Guard

Modeled on `NingX-EnggTeam`'s three-hook architecture (pure Python stdlib, zero external dependencies):

| Hook | Trigger Event | What It Does |
| --- | --- | --- |
| [`session-brief.py`](session-brief.py) | `SessionStart` | Prints the 7-role roster, playbook paths, and non-negotiable gates |
| [`keyword-trigger.py`](keyword-trigger.py) | `UserPromptSubmit` | Scans prompt against [`../references/keyword-triggers.json`](../references/keyword-triggers.json) and injects only matching playbook + checklist + extracted folder paths |
| [`safety-guard.py`](safety-guard.py) | `PreToolUse` (`Write\|Edit\|MultiEdit`) | Exits `2` to block hardcoded live secrets (`sk_live_`, `rzp_live_`, `ghp_`, `AKIA`), `transition: all`, or `outline: none` without `:focus-visible` |

Wired automatically in [`hooks.json`](hooks.json) for Claude Code plugins.

## Manual Self-Test
```bash
echo '{"prompt":"add razorpay webhook in fastapi"}' | python hooks/keyword-trigger.py
python hooks/session-brief.py
```
