# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A distributable design skill. There is **no runtime, no dependencies, no build, and no test suite** — the deliverable is Markdown that another agent reads mid-task, in a *different* repository. "Correctness" here means: the instructions produce the right behavior when a model follows them, the `{{placeholders}}` resolve, and the one shell script runs against a real project.

`AGENTS.md` is the contribution contract (and doubles as setup docs for non-Claude harnesses). Read it before editing `skills/design/`.

## Architecture

### The binding-file indirection

The skill is brand-neutral by construction — nothing about any product is in it. Instead:

```
skills/design/assets/design-context.template.md   the schema (frontmatter fields + prose sections)
        ↓ setup-wizard.md fills it in, in the HOST project
<host-repo>/.claude/design-context.md             the binding: system name, paths, fonts, rejects
        ↓ read by SKILL.md chapter 0, before anything else
every {{field}} in every procedure resolves from it
```

`.claude/design-context.md` never exists in *this* repo — it is written into projects the skill is installed in. Same for `design-mockups/` (the output dir). Don't create either here.

This makes the template a **hard interface**: a `{{field}}` a procedure reads must exist in the template's frontmatter, and a template field nothing reads is dead weight. Both directions are checkable (below).

### Entry point and procedures

`skills/design/SKILL.md` is the engine and the only file an agent enters through. Its chapter 0 bootstraps the binding file (run the wizard if missing); chapter 11 routes to the procedure files. Procedures are **not separately-invocable skills** — SKILL.md tells the agent to Read the matching `.md` and follow it, and they chain (`discovery-questions` → `wireframe` → `make-a-prototype` → `polish-pass`).

`polish-pass.md` is an umbrella that re-runs the four standalone review procedures as parallel agents; their content is intentionally duplicated in summary form there. Editing a review procedure means checking whether `polish-pass.md`'s corresponding agent brief still matches.

SKILL.md's frontmatter `description` is the trigger surface — it decides when Claude Code auto-invokes the skill. Changing it changes what fires the skill.

### The one executable

`skills/design/scripts/build-mockup-css.sh` runs **in the host project**, not here. It parses `.claude/design-context.md` frontmatter with awk/grep (`fm()`), then branches on `css_framework` (`tailwind-v4` / `tailwind-v3` / `css-vars` / `other`) and picks a one-off runner from `package_manager` (`pnpm dlx` / `yarn dlx` / `bunx` / `npx --yes`). `@source "."` in the generated `_input.css` is load-bearing: the output dir is gitignored, so Tailwind skips it otherwise.

### Two shipping paths, one payload

| Path | Mechanism | Consumers |
|---|---|---|
| Claude Code plugin | `.claude-plugin/plugin.json` + a self-hosting one-plugin `marketplace.json` | `/plugin install design@scanadi-design` |
| Copy-in | `install.sh` → `<project>/.claude/skills/design` (or `--global`, or `--path DIR`) | Codex, Cursor, Gemini CLI, any AGENTS.md harness |

Both ship the same `skills/design/` tree. Anything added there must work with no plugin machinery — no plugin-only paths, no assumption that Claude Code is the host.

## Checks

No test runner. These are the actual verifications:

```bash
# Plugin + marketplace manifests
claude plugin validate . --strict

# Placeholder ↔ template fields agree in BOTH directions (silence = pass)
diff <(grep -ohE '\{\{[a-z_]+\}\}' skills/design/*.md | tr -d '{}' | sort -u) \
     <(awk '/^---$/{n++;next} n==1' skills/design/assets/design-context.template.md \
       | grep -oE '^[a-z_]+' | sort -u)

# Shell syntax
bash -n skills/design/scripts/build-mockup-css.sh install.sh
```

For `build-mockup-css.sh`, exit 0 is not evidence. Verify against a real project: token blocks survive the `@import` chain into `_tw.css`, utilities generate from the gitignored output dir, and the dark variant is emitted.

Version lives in `.claude-plugin/plugin.json`.

## Invariants when editing `skills/design/`

- **No product-specific facts.** Any statement true of one company's design system belongs in that project's `design-context.md`. A brand-name leak defeats the whole design.
- **Prompts, not prose.** These files are read by a model mid-task. Phased, concrete, checkable. Cut anything that doesn't change what the agent does.
- **Harness features degrade, never gate.** Parallel subagents (`Agent`) and structured questions (`AskUserQuestion`) are named as Claude Code's mechanism with a stated fallback — sequential reviewers, numbered plain-text questions. Never write a step that a harness lacking them would have to skip.
- **Wizard update mode preserves prose.** `## Rejects`, `## Signature patterns`, `## UX nuances` encode human judgment detection can't regenerate; re-running the wizard re-detects frontmatter and diffs, it does not overwrite these.
- **Template examples are commented-out writing guides.** The wizard is instructed to delete them, not to leave them as content.

## Docs that duplicate each other

Changing the skill's file layout or the install/pointer instructions means updating in lockstep:

- `README.md` — layout tree, install steps, supported-stacks table
- `AGENTS.md` — shorter tree, the AGENTS.md pointer block
- `install.sh` — prints that same pointer block (and its `usage()` repeats the install commands)
- `.claude-plugin/plugin.json` / `marketplace.json` — descriptions, which should track SKILL.md's frontmatter description
