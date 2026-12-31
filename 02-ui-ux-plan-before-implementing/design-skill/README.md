# design-skill

A portable design skill for coding agents — Claude Code, Codex, Cursor, Gemini CLI, or anything that reads Markdown instructions. It produces standalone HTML/CSS/JS design artifacts — clickable prototypes, low-fi wireframes, hi-fi variations, live-tweakable mockups — plus five design-review passes that audit and fix their own output.

It is **brand-neutral**. Nothing about a particular product is baked into the skill. On first use it runs a setup wizard that inspects the repo it's installed in, asks what it can't detect, and writes a single binding file — `.claude/design-context.md` — naming that project's design system, sources of truth, fonts, icon set, and the looks it rejects. Every procedure reads from that file.

Install it in a second project and the skill produces artifacts in *that* project's design language, with no edits to the skill itself.

## Install

**Claude Code** — no clone needed:

```
/plugin marketplace add scanadi/design-skill
/plugin install design@scanadi-design
```

**Codex, Cursor, Gemini CLI, or any other harness** — copy the skill in and point your agent instructions at it:

```bash
git clone https://github.com/scanadi/design-skill.git
bash design-skill/install.sh /path/to/your/project    # → <project>/.claude/skills/design
```

The installer prints the block to paste into your project's `AGENTS.md`. The `.claude/skills/` path is only a convention — pass `--path DIR` to install anywhere. See [AGENTS.md](AGENTS.md) for the full non-Claude setup.

Or install once for every project on the machine:

```bash
bash install.sh --global                              # → ~/.claude/skills/design
```

Project-local is the better default — the skill's binding file lives in the project anyway, and a per-project copy can be tuned without affecting others.

## First run

Open the target project in your agent and say:

```
run the design setup wizard
```

The wizard:

1. **Detects** the stack — package manager, framework, CSS framework and version, design docs, token definitions, component directories, route/nav sources, fonts, icon library, dark-mode mechanism.
2. **Reports** what it found, with the file that proved each detection.
3. **Asks** only what detection couldn't settle — most importantly what the design system is *called*, what its character is, and what it *rejects*.
4. **Derives a design doc** if the project has tokens but no written design system — reading the tokens and the real components, with every statement traced to a file. You approve it before it lands.
5. **Writes** `.claude/design-context.md`.
6. **Wires and verifies** the CSS build: compiles the project's real stylesheet into the mockup directory, builds a throwaway smoke-test page, and confirms in a browser that tokens resolve and both fonts render as themselves.

Anything it can't determine goes into an `## Unresolved` section rather than becoming a confident guess — a wrong path in this file silently corrupts every mockup built afterwards.

Then ask for a mockup. The skill runs its discovery round and builds into the output directory the wizard configured (default `design-mockups/`, gitignored).

## What the binding file holds

```
frontmatter    system name and character, product context, target framework,
               paths to design doc / tokens / components / route sources,
               css framework, package manager, output dir, dark-mode mechanism,
               build command, fonts, base size, icon library and banned sets,
               primary and accent tokens, neutral hue, radius/elevation/spacing scales

## Rejects              the looks this system treats as defects on sight
## Signature patterns   named components a mockup must reproduce, not reinvent
## UX nuances           product conventions that override the general rules
## State contract       the real hover / active / focus / disabled / transition values
## Real-content sources where nav labels and taxonomy are lifted from
## Unresolved           open questions, never guessed at
```

`## Rejects` and `## State contract` are what give the review passes teeth. A project that fills them in gets audits that enforce its actual system; a project that leaves them empty gets generic advice, and the skill says so.

## Layout

```
install.sh                          install into a project, or --global
AGENTS.md                           cross-harness setup + repo contribution rules
.claude-plugin/plugin.json          Claude Code plugin manifest
.claude-plugin/marketplace.json     one-plugin marketplace, so the repo self-hosts
skills/design/
  SKILL.md                          the engine — loads the binding file, then designs
  setup-wizard.md                   detect → report → ask → write → verify
  write-design-doc.md               derives a design doc from tokens + real components
  design-principles.md              general craft, loaded on demand
  discovery-questions.md            kickoff question protocol
  wireframe.md                      low-fi, greyscale, disposable exploration
  make-a-prototype.md               clickable, real state, real feedback
  make-tweakable.md                 in-page tweak panel, bottom-right, persisted
  generate-variations.md            3+ options across substantive axes
  accessibility-audit.md            WCAG AA, 4 parallel reviewers, auto-fix
  ai-slop-check.md                  generic-AI tropes + the project's own rejects
  hierarchy-rhythm-review.md        size/weight/color signals, scale discipline
  interaction-states-pass.md        every state verified against the contract
  polish-pass.md                    the four reviews in parallel, then fix
  assets/design-context.template.md the binding file template
  scripts/build-mockup-css.sh       compiles project CSS into the mockup dir
```

## Supported stacks

The build helper reads `css_framework` from the binding file:

| Value | Behaviour | Verified |
|---|---|---|
| `tailwind-v4` | Generates `_input.css` importing the project's entry CSS with `@source "."`, compiles via the Tailwind v4 CLI | tokens + utilities + dark variant |
| `tailwind-v3` | Generates an input with the `@tailwind` directives, compiles with the detected config and a content glob | tokens + utilities + dark variant + preflight |
| `css-vars` | Copies the token stylesheet into the output dir as `_tokens.css` to link directly | copy + link path |
| `other` | Same as `css-vars` | — |

Tailwind v4 is the expected default; v3 is a working fallback for older projects. Both were tested end-to-end against synthetic projects — token blocks surviving the `@import` chain, utilities generated from the gitignored mockup directory, and the dark variant emitted.

Package manager is honoured for the one-off runner (`pnpm dlx` / `npx --yes` / `yarn dlx` / `bunx`).

## Re-running the wizard

Say *re-run the design setup wizard*. Update mode re-detects, **diffs against the recorded values**, and asks only where detection and the file disagree. The prose sections are preserved — they encode human judgment that detection can't regenerate.

Worth doing after a Tailwind major upgrade, an icon-library swap, a design-system rename, or a directory restructure.

## Notes

- **Harness-independent.** Two procedures use parallel subagents (review passes) and structured multiple-choice questions (discovery, wizard). Where a harness lacks either, they degrade — sequential reviewers, plain numbered questions — rather than failing. Detail under *Harness capabilities* in `skills/design/SKILL.md`.
- Verification screenshots want a browser automation CLI (Playwright or similar) available on PATH. Most block `file://`, so the procedures serve over `python3 -m http.server`.
- The skill is for exploring UI before it is built. It does not ship production components.
