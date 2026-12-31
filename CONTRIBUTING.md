<!-- anim-header:start -->
<p align="center">
  <img src="assets/docs-banner.svg" alt="CONTRIBUTING.md Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="README.md">🏠 Home</a> •
  <a href="RESEARCH_METHODOLOGY.md">Verification Matrix</a> •
  <a href="docs/security-and-licensing.md">Security &amp; Licensing</a> •
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<img src="assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Contributing to Ultimate-AI-Agent-Skills

Thank you for helping keep this AI agent skill library accurate, practical, and safe!

## Core Principles

1. **Verify before documenting:** Every GitHub URL, branch name, license, installation command, folder path, and API snippet must be verified against the live upstream repository or official docs. Never fabricate API methods or flags.
2. **Respect the 7-category structure:** Keep **exactly 7 primary category guides** inside `skills/` (`01-*.md` through `07-*.md`), each documenting **3 curated repositories**. Put deep cross-cutting material inside `docs/`, runnable/reference samples inside `examples/`, and QA criteria inside `evaluation/`.
3. **Preserve licensing integrity:** Do not copy copyrighted repository source files wholesale. Summarize workflows in original language, cite short canonical snippets where permitted, and link back to upstream docs. Always separate **code licenses** from **model weight licenses**.
4. **Prioritize safety & human gates:** Any workflow involving payments, multi-GB downloads, paid APIs, external publishing, custom code execution, or voice cloning must preserve explicit security safeguards and human-approval checkpoints.

## How to Propose an Update

1. Fork the repository and create a feature branch:
   ```bash
   git checkout -b docs/update-category-0X
   ```
2. Update the relevant skill guide, checklist, example, and (if repository metadata changed) [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md).
3. Run a quality check before opening a PR:
   - Confirm all internal relative links resolve cleanly.
   - Confirm all external GitHub URLs return HTTP 200 and are not unexpectedly archived.
   - Confirm Markdown tables, code fences, and headings format cleanly.
   - Confirm **zero secrets, tokens, or real API keys** appear anywhere in your diff.
4. Submit a clear pull request explaining **what changed**, **why**, and **how you verified it** (date + source).

## Replacing an Archived or Unmaintained Repository

When an upstream repository becomes archived, deleted, or critically unmaintained:
- Document the maintenance status transparently in the category guide and `RESEARCH_METHODOLOGY.md`.
- Verify a suitable active replacement (ideally permissive license, strong docs, recent commits, clean API).
- Update installation instructions, license warnings, checklists, and examples to match.

<!-- anim-footer:start -->

<img src="assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
