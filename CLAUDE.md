# CLAUDE.md — Ultimate-AI-Agent-Skills

Read **[`AGENTS.md`](AGENTS.md)** first — it is the master constitution for this repository.

## Fast Routing Rules
1. Match the user's request against **[`rules/keyword-triggers.md`](rules/keyword-triggers.md)** (machine source: [`references/keyword-triggers.json`](references/keyword-triggers.json)).
2. Load **only** the 1–2 matching playbooks in `skills/01-*.md` – `skills/07-*.md` (or compact wrappers in `plugin/skills/*/SKILL.md`).
3. Pull reference code/skills on demand from `01-high-quality-image-generation/` – `07-subtitles-autodubbing-user-choice/` — **never scan or dump all 3,908 files at once**.
4. Enforce every checkpoint in **[`rules/human-approval-gates.md`](rules/human-approval-gates.md)**:
   - UI/UX: **Never start coding before Step 10 approval.**
   - Payments: **Never expose secrets, skip raw-body HMAC checks, or execute money-moving actions without confirmation.**
   - Dubbing: **Follow the 12-step user-controlled flow, verify voice consent, and flag `CC-BY-NC-4.0` / `CPML` non-commercial weights.**
5. Validate outputs using the matching checklist under `evaluation/` before finishing.

For install and workflow examples across IDEs, see **[`USE.md`](USE.md)**.
