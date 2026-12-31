# AGENTS.md

Instructions for coding agents. This file covers two audiences: agents working **on** this repository, and users wiring the skill **into** their own project for a non-Claude harness.

## What this repository is

A portable design skill for coding agents. It produces standalone HTML/CSS/JS design artifacts — clickable prototypes, low-fi wireframes, hi-fi variations, live-tweakable mockups — plus five review passes that audit and fix their own output.

It is brand-neutral by construction. Nothing about a specific product is baked in. On first use a setup wizard inspects the host project and writes `.claude/design-context.md`, which names that project's design system, sources of truth, fonts, icon set, and rejected looks. Every procedure resolves its `{{placeholders}}` from that file.

```
skills/design/SKILL.md            the engine — loads the binding file, then designs
skills/design/setup-wizard.md     detect → report → ask → write → verify
skills/design/*.md                one phased procedure per task
skills/design/assets/             the binding-file template
skills/design/scripts/            CSS build helper
.claude-plugin/                   Claude Code plugin + marketplace manifests
```

## Using it from Codex, Cursor, Gemini CLI, or any AGENTS.md-based harness

The skill is plain Markdown, so it works anywhere. Two steps:

**1. Copy the skill into your project.**

```bash
bash install.sh /path/to/your/project          # → <project>/.claude/skills/design
bash install.sh /path/to/your/project --path .agents/design
```

The `.claude/skills/` path is only a convention — nothing outside Claude Code cares where the files live.

**2. Point your agent instructions at it.** Add this to your project's `AGENTS.md`:

```markdown
## Design work

For any UI mockup, prototype, wireframe, design exploration, or design review,
read `.claude/skills/design/SKILL.md` and follow it. It will load
`.claude/design-context.md` (or run its setup wizard if that file is missing)
before producing anything.
```

Adjust the path if you installed elsewhere. That is the whole integration — there is no runtime, no dependency, no build step.

## Harness capabilities

Two procedures lean on capabilities not every harness has. Both degrade; neither is a reason to skip a step.

- **Parallel subagents** — the review procedures dispatch several independent reviewers at once. Without subagents, run them sequentially in one context. Same findings, longer wall-clock.
- **Structured questions** — discovery and wizard rounds batch several multiple-choice questions. Without a structured-question tool, ask the same questions as a numbered plain-text list and wait for answers before designing.

Full detail is under *Harness capabilities* in `skills/design/SKILL.md`.

## Working on this repository

- **`skills/design/*.md` are prompts, not prose.** They are read by a model mid-task. Keep them concrete, phased, and checkable. Cut anything that doesn't change what the agent does.
- **Never reintroduce product-specific facts.** Any statement true of one company's design system belongs in that project's `design-context.md`, not here. A brand-name leak defeats the entire point.
- **Placeholders must resolve.** Every `{{field}}` used in a procedure must exist in `skills/design/assets/design-context.template.md`, and every template field should be read by something. Check both directions before committing.
- **Validate the plugin after touching manifests:** `claude plugin validate . --strict`.
- **Verify the build helper against real projects** when changing `scripts/build-mockup-css.sh`. Exit code 0 is not evidence: confirm token blocks survive the `@import` chain, utilities generate from the gitignored output directory, and the dark variant is emitted.
