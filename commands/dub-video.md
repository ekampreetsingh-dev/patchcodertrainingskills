---
description: Run the Media & Dubbing Engineer workflow (07-subtitles-and-auto-dubbing) with mandatory approval gates and QA verification.
role: agents/media-dubbing-engineer.md
playbook: skills/07-subtitles-and-auto-dubbing.md
---

# `/dub-video`

Activate role **[`media-dubbing-engineer`](../agents/media-dubbing-engineer.md)** and execute the workflow in **[`../skills/07-subtitles-and-auto-dubbing.md`](../skills/07-subtitles-and-auto-dubbing.md)**.

## Checklist Before Returning Done
1. Confirm commercial vs. non-commercial use up front (flag Seamless CC-BY-NC-4.0 & XTTS CPML!).
2. Prefer active fork idiap/coqui-ai-TTS (coqui-tts) over stale coqui-ai/TTS.
3. Pause at Steps 5 (subtitle edit), 6 (target langs), 8 (voice + consent!), and 11 (preview).
4. Restrain time-stretching (0.88x–1.18x), normalize loudness, and deliver UTF-8 SRT/VTT sidecars.

- Final pass against **[`../evaluation/dubbing-quality-checklist.md`](../evaluation/dubbing-quality-checklist.md)**.
- Reference templates in **[`../examples/dubbing/`](../examples/dubbing/)** and extracted sources in **[`../07-subtitles-autodubbing-user-choice/`](../07-subtitles-autodubbing-user-choice/)**.
