<!-- anim-header:start -->
<p align="center">
  <img src="../assets/eval-banner.svg" alt="Quality & Security QA Gate Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="image-quality-checklist.md">Image</a> •
  <a href="ui-ux-quality-checklist.md">UI/UX</a> •
  <a href="animation-quality-checklist.md">Animation</a> •
  <a href="presentation-quality-checklist.md">Deck</a> •
  <a href="payment-security-checklist.md">Payments</a> •
  <a href="dubbing-quality-checklist.md">Dubbing</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Subtitles & Automatic Dubbing Quality Checklist

Use this checklist across all **12 stages** of the user-controlled dubbing workflow.  
**Related Skill:** [07-subtitles-and-auto-dubbing.md](../skills/07-subtitles-and-auto-dubbing.md)

## 1. Consent, Privacy & Licensing Gate
- [ ] Commercial vs. non-commercial/research use confirmed **before** selecting translation or TTS models
- [ ] **Verified license audit:**
  - `m-bain/whisperX`: `BSD-2-Clause` code (check `faster-whisper`, `wav2vec2`, `pyannote` model cards)
  - `facebookresearch/seamless_communication`: **`CC-BY-NC-4.0` weights — NOT cleared for commercial use!**
  - `idiap/coqui-ai-TTS` (`coqui-tts`, replacing stale `coqui-ai/TTS`): `MPL-2.0` code; **XTTS pretrained weights = `CPML` (NOT cleared for commercial use!)**
- [ ] **Explicit documented voice consent** obtained before cloning or mimicking any real person's voice
- [ ] Clear disclosure plan if synthetic voices are published publicly

## 2. Transcription, Timestamps & Diarization (Steps 1–5)
- [ ] Source media inspected cleanly (`ffprobe`: duration, channels, sample rate, codecs)
- [ ] Original language detected and verified (handles code-switching if present)
- [ ] Word-level forced alignment verified via `whisperX` (no drifting blocks or hallucinated silence text)
- [ ] Speaker IDs (`SPEAKER_00`, `SPEAKER_01`, ...) consistent across turns
- [ ] **User reviewed and approved edited source subtitles** (proper nouns, acronyms, numbers, punctuation) in Step 5

## 3. Translation & Subtitle Readability (Steps 6–7)
- [ ] Target language(s) explicitly selected by user
- [ ] Translation captures meaning, register/tone, and glossary terminology accurately
- [ ] Phrasing tuned to **duration budget** (natural syllable count fitting original speaking slot)
- [ ] Subtitles obey readability standards: max 2 lines, clean semantic line breaks, typical reading speed ≤ 17–20 CPS, minimum display gap between cues

## 4. Voice Synthesis, Sync & Audio Mix (Steps 8–10)
- [ ] Each speaker mapped to a distinct, user-approved voice in Step 8
- [ ] Zero mispronounced acronyms/numbers, clipping, robotic skips, or hallucinated trailing syllables
- [ ] Segment time-stretching restrained (typically `0.88×–1.18×` max — **no chipmunk speech**; rephrase text if longer!)
- [ ] Loudness normalized consistently (e.g., `-14` to `-16 LUFS` for web video), clean fades/no pops at segment boundaries
- [ ] Background music/ambient audio preserved smoothly (ducked cleanly under dialogue) when separating stems

## 5. Preview & Final Export (Steps 11–12)
- [ ] Representative preview clip generated (covering speaker transitions) and **approved by user** in Step 11
- [ ] Final muxed video (`MP4`) verified for A/V sync across start, middle, and end
- [ ] Clean `.SRT`/`.VTT` subtitle files verified UTF-8 encoded (preserving diacritics/non-Latin scripts!) and delivered alongside video

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
