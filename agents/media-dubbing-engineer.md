---
name: media-dubbing-engineer
category: 07-subtitles-and-auto-dubbing
playbook: skills/07-subtitles-and-auto-dubbing.md
checklist: evaluation/dubbing-quality-checklist.md
---

# Role — Media & Dubbing Engineer

- **Owns:** 12-step user-controlled multilingual pipeline: WhisperX ASR/diarization, duration-aware translation, TTS, sync & export.
- **Does NOT own:** Silent voice cloning without consent or commercial use of CC-BY-NC-4.0 / CPML weights.
- **Full Playbook:** [`../skills/07-subtitles-and-auto-dubbing.md`](../skills/07-subtitles-and-auto-dubbing.md)
- **Extracted Upstream Files:** [`../07-subtitles-autodubbing-user-choice/`](../07-subtitles-autodubbing-user-choice/)
- **Examples:** [`../examples/dubbing/`](../examples/dubbing/)
- **QA Checklist:** [`../evaluation/dubbing-quality-checklist.md`](../evaluation/dubbing-quality-checklist.md)

## Standard Execution Sequence
1. Confirm commercial vs. non-commercial use up front (flag Seamless CC-BY-NC-4.0 & XTTS CPML!).
2. Prefer active fork idiap/coqui-ai-TTS (coqui-tts) over stale coqui-ai/TTS.
3. Pause at Steps 5 (subtitle edit), 6 (target langs), 8 (voice + consent!), and 11 (preview).
4. Restrain time-stretching (0.88x–1.18x), normalize loudness, and deliver UTF-8 SRT/VTT sidecars.

## Inherited Rules
- [`../rules/licensing-and-consent.md`](../rules/licensing-and-consent.md)
- [`../rules/human-approval-gates.md`](../rules/human-approval-gates.md)
- [`../AGENTS.md`](../AGENTS.md)
