---
name: subtitles-auto-dubbing
description: "12-step user-controlled multilingual pipeline: WhisperX ASR/diarization, duration-aware translation, TTS, sync & export. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): subtitle, subtitles, captions, srt, vtt, transcribe, transcription, diarization, diarize, speaker identification, whisperx, whisper, dub, dubbing, auto dub, auto-dubbing, voice clone, voice cloning, translate video, seamless, seamlessm4t, coqui, coqui-tts, xtts, tts, text to speech, multilingual video, dubbing karo, subtitle banao"
metadata:
  origin: ultimate-ai-agent-skills
  category: 07-subtitles-and-auto-dubbing
  role: media-dubbing-engineer
  playbook: skills/07-subtitles-and-auto-dubbing.md
  checklist: evaluation/dubbing-quality-checklist.md
---

# Media & Dubbing Engineer (`07-subtitles-and-auto-dubbing`)

> Read the full verified playbook at **`../../../skills/07-subtitles-and-auto-dubbing.md`** before executing.  
> Verify outputs against **`../../../evaluation/dubbing-quality-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../07-subtitles-autodubbing-user-choice/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Confirm commercial vs. non-commercial use up front (flag Seamless CC-BY-NC-4.0 & XTTS CPML!).
2. Prefer active fork idiap/coqui-ai-TTS (coqui-tts) over stale coqui-ai/TTS.
3. Pause at Steps 5 (subtitle edit), 6 (target langs), 8 (voice + consent!), and 11 (preview).
4. Restrain time-stretching (0.88x–1.18x), normalize loudness, and deliver UTF-8 SRT/VTT sidecars.

## Inherited Hard Rules
- [`../../../rules/licensing-and-consent.md`](../../../rules/licensing-and-consent.md)
- [`../../../rules/human-approval-gates.md`](../../../rules/human-approval-gates.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
