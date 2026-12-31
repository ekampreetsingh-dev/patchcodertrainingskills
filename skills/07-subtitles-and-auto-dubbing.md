<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-07-dubbing.svg" alt="Skill 07 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/dubbing-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/dubbing/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 07 — Subtitles and Automatic Dubbing

> **Category ID:** `07-subtitles-and-auto-dubbing`  
> **Primary Repositories:** 3 (+ 1 verified active maintenance fork) — verified 2026-12-30 via GitHub API  
> **Repository Mix:** 1 ASR/Alignment Tool · 1 Research Model Repository · 1 TTS Library *(original `coqui-ai/TTS` unmaintained since 2024-08-16; active fork **`idiap/coqui-ai-TTS`** recommended!)*  
> **Companion Checklist:** [dubbing-quality-checklist.md](../evaluation/dubbing-quality-checklist.md) · **Examples:** [examples/dubbing/](../examples/dubbing/)

> [!WARNING]
> **Voice Consent & Commercial-Use Notice:**
> 1. **Never clone or synthesize a real person's voice without explicit, documented consent.**
> 2. **Non-commercial model weight restrictions:** Both Meta's **Seamless** pretrained checkpoints (`CC-BY-NC-4.0` verified in `LICENSE`) and Coqui's **XTTS** pretrained checkpoints (`CPML`) **prohibit commercial use** under their standard public weights—separate engine code licenses from model weight licenses!

---

## A. Category Overview

### Purpose
Equip an AI agent to orchestrate a **transparent, user-controlled, multilingual subtitle and automatic dubbing pipeline**—combining accurate word-level transcription and speaker diarization (**`m-bain/whisperX`**), multimodal speech-to-speech/text translation (**`facebookresearch/seamless_communication`**), and expressive multilingual TTS / voice cloning (**`coqui-ai/TTS`** → active fork **`idiap/coqui-ai-TTS`**).

### What the AI Agent Should Be Capable Of Doing
- Guiding users through all **12 controlled stages** from raw video/audio upload to final exported dubbed video with synced subtitles.
- Detecting source language automatically, transcribing with **word-level timestamps**, identifying multiple speakers (diarization), and exporting clean `.SRT`/`.VTT`/`.JSON` subtitles.
- Providing an **editable subtitle checkpoint** before translation and synthesis (fixing domain jargon, proper nouns, timing, and line breaks).
- Translating dialogue into one or more user-selected target languages while preserving meaning, tone, terminology, and **speaking-duration budgets** (isochrony).
- Presenting **available voice options** (and licensing/consent requirements) so the user explicitly chooses voices per speaker before audio generation.
- Time-aligning generated dubbed segments against original speech timing (pacing adjustments, silence preservation, optional ducked background audio/M&E mix) and generating a **preview** before final muxed export via FFmpeg.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | Source video/audio file (`MP4`, `MKV`, `MOV`, `WAV`, `MP3`), optional glossary/names list, target language(s), speaker-voice mapping + consent attestation, commercial vs. research flag |
| **Output** | Source transcript + speaker-labeled `.SRT`/`.VTT`/`.JSON`, user-reviewed translated subtitles per language, dubbed audio track(s) (`WAV`/`AAC`), preview clip, and final muxed video (`MP4` with embedded or soft/burned-in subtitles) |

### Important Limitations
- **Maintenance status of `coqui-ai/TTS`:** Although **not** formally flagged as archived on GitHub (`archived=False`), `coqui-ai/TTS` has had **no pushes since `2024-08-16`** following Coqui's shutdown. Always use the verified active continuation fork **`idiap/coqui-ai-TTS`** (PyPI: `coqui-tts`, pushed `2026-12-23`, 2,365★)!
- **Strict commercial licensing traps:** Check **model weight licenses** (`CC-BY-NC-4.0` for Seamless weights; `CPML` for XTTS-v2 weights) separately from code licenses (`MIT`, `MPL-2.0`, `BSD-2-Clause`).
- **GPU & FFmpeg required:** Local WhisperX, Seamless, and XTTS inference require FFmpeg on `PATH` and strongly benefit from an NVIDIA GPU (CUDA).
- **Lip-sync ≠ audio dubbing:** This skill aligns dubbed speech duration and subtitles accurately; full visual lip-reanimation requires a separate downstream video model (outside this category).

---

## B. Three GitHub Repositories (+ Verified Active Fork)

### 1. m-bain / whisperX

1. **Repository name:** `m-bain/whisperX` *(Classification: Speech Transcription, Forced Alignment & Diarization Library/CLI)*
2. **Original GitHub URL:** https://github.com/m-bain/whisperX
3. **Main purpose:** Fast automatic speech recognition (ASR) built on Whisper (`faster-whisper`) adding **accurate word-level timestamps** (wav2vec2 forced alignment), Voice Activity Detection (**VAD**) pre-segmentation, batched inference, and **speaker diarization** (via `pyannote.audio`).
4. **Important features:**
   - **Up to 70× realtime batched transcription** (with `faster-whisper` large-v2/v3 backend on GPU) with low hallucination rates thanks to VAD chunking.
   - **Phoneme-level forced alignment** yielding millisecond-accurate word timestamps essential for tight subtitles and dubbing segment boundaries.
   - **Multi-speaker diarization** attributing each utterance to `SPEAKER_00`, `SPEAKER_01`, etc. (using Hugging Face `pyannote` models + `HF_TOKEN`).
   - Direct subtitle exports (`srt`, `vtt`, `tsv`, `txt`, `json`).
5. **Technologies and frameworks:** Python (`3.10–3.13`), PyTorch, `faster-whisper` (CTranslate2), `wav2vec2` alignment models, `pyannote.audio`, FFmpeg, CUDA/cuDNN (CPU supported, slower).
6. **Installation instructions:** *(verified PyPI & system prerequisite)*
   ```bash
   # Prerequisite: FFmpeg on system PATH
   python -m venv .venv
   # Activate venv, then:
   pip install whisperx
   ```
   *(Check `CUDNN_TROUBLESHOOTING.md` in repo if encountering CUDA/cuDNN mismatches; note Python 3.14+ may not yet have prebuilt wheels for all dependencies.)*
7. **API and integration information:**
   - CLI example (exact flags vary slightly by version; confirm via `whisperx --help`):
     - Transcribe, align, and diarize to `.srt`/`.json` using `--diarize --hf_token <HF_TOKEN>` (requires accepting Hugging Face `pyannote` model terms).
   - Python API workflow: `whisperx.load_model()` → `model.transcribe()` → `whisperx.load_align_model()` → `whisperx.align()` → `DiarizationPipeline` → `whisperx.assign_word_speakers()`.
8. **Important folders and files:**
   - `whisperx/` (ASR, alignment, diarization, VAD, subtitles writers, CLI)
   - `tests/`, `figures/`, `.github/`
   - `README.md`, `EXAMPLES.md`, `CUDNN_TROUBLESHOOTING.md`, `pyproject.toml`, `uv.lock`, `LICENSE`
9. **Best implementation examples:**
   - Running `whisperX` as **Steps 2–4** of the dubbing pipeline to produce clean speaker-attributed `.json` (word timestamps) and `.srt` subtitles that feed both human review and segment-length-constrained translation.
10. **How an AI agent can use it:**
    - Use `whisperX` as the **gold-standard transcription, language-detection, timestamping, and speaker-ID stage** (vastly more accurate timestamps for dubbing than vanilla Whisper!).
    - Always verify `FFmpeg` availability and Python version (`3.10–3.13`) before installing.
11. **Strengths and limitations:**
    - *Strengths:* Crisp word-level alignment, built-in speaker diarization, active repo (27,293★, pushed `2026-12-24`, default branch `main`), permissive **BSD-2-Clause** license.
    - *Limitations:* Diarization requires gated `pyannote` Hugging Face terms + `HF_TOKEN`; alignment accuracy varies on very rare/low-resource languages lacking wav2vec2 phoneme models; GPU strongly recommended.
12. **Licence and commercial-use considerations:**
    - **`whisperX` code:** `BSD-2-Clause` (commercial use permitted with notice).
    - **Downloaded sub-models:** Verify individual `faster-whisper`, `wav2vec2`, and `pyannote.audio` Hugging Face model cards (some diarization checkpoints require gating/license review).
13. **Documentation links:**
    - Repository: https://github.com/m-bain/whisperX
    - Examples: https://github.com/m-bain/whisperX/blob/main/EXAMPLES.md
    - cuDNN Troubleshooting: https://github.com/m-bain/whisperX/blob/main/CUDNN_TROUBLESHOOTING.md

---

### 2. facebookresearch / seamless_communication

1. **Repository name:** `facebookresearch/seamless_communication` *(Classification: Research Model Repository — Multilingual Speech/Text Translation)*
2. **Original GitHub URL:** https://github.com/facebookresearch/seamless_communication
3. **Main purpose:** Meta AI's foundational multilingual translation model suite—**SeamlessM4T (v2)**, **SeamlessExpressive** (preserving vocal style, prosody, and emotion across languages), and **SeamlessStreaming**—covering speech-to-speech, speech-to-text, text-to-speech, and text-to-text translation across ~100 languages.
4. **Important features:**
   - **Unified multilingual translation:** Direct S2ST, S2TT, T2ST, T2TT, and ASR without chaining multiple fragile third-party models.
   - **SeamlessExpressive:** Aims to retain speaker emotion, rhythm, pauses, and vocal characteristics during translated speech synthesis (research preview).
   - **SeamlessStreaming:** Low-latency simultaneous translation architectures.
   - Includes `Seamless_Tutorial.ipynb`, `demo/`, `docs/`, and `ggml/` exploration support.
   - **Verified Repository Status:** Active (`archived=False`, 11,930★, pushed `2026-12-07`, default branch `main`).
5. **Technologies and frameworks:** Python, PyTorch, `fairseq2`, Jupyter Notebook, optional `ggml` tooling, Hugging Face / Meta model checkpoints.
6. **Installation instructions:** *(consult repo `README.md` / `pyproject.toml` for exact `fairseq2` wheel matching your PyTorch/CUDA)*
   ```bash
   git clone https://github.com/facebookresearch/seamless_communication.git
   cd seamless_communication
   pip install .
   ```
   Also accessible via Hugging Face `transformers` for SeamlessM4T v2 inference (verify model card license first).
7. **API and integration information:**
   - High-level `Translator` class inside `src/seamless_communication/inference/` supporting tasks (`S2ST`, `S2TT`, `T2ST`, `T2TT`, `ASR`) with source/target language codes.
   - **Important for user-controlled dubbing:** Use **`T2TT` (text-to-text)** after the user edits the WhisperX transcript so corrections propagate cleanly into translation—or compare against **`S2ST` / SeamlessExpressive** strictly as an *optional non-commercial research preview*!
8. **Important folders and files:**
   - `src/`, `demo/`, `docs/`, `ggml/`, `tests/`
   - `Seamless_Tutorial.ipynb`, `setup.py`, `pyproject.toml`, `dev_requirements.txt`
   - `LICENSE` (**CC-BY-NC-4.0**), `MIT_LICENSE`, `SEAMLESS_LICENSE`, `ACCEPTABLE_USE_POLICY`, `README.md`
9. **Best implementation examples:**
   - `Seamless_Tutorial.ipynb` in the repository root for end-to-end multilingual speech & text translation demos.
   - Translating reviewed SRT dialogue chunks (`T2TT`) per speaker turn while preserving target duration limits before handing text to a chosen TTS engine.
10. **How an AI agent can use it:**
    - Deploy in **research, prototyping, or explicitly non-commercial** multilingual translation/expressive-dubbing pipelines.
    - **Before selecting Seamless for a commercial product**, STOP and flag the `CC-BY-NC-4.0` model license—recommend a commercially licensed translation API or open commercial model (e.g., Apache/MIT NMT/LLM checked for commercial rights) instead!
11. **Strengths and limitations:**
    - *Strengths:* Impressive ~100-language coverage, prosody/emotion-aware SeamlessExpressive research, active repo (`2026-12-07`), unified S2ST/T2TT architecture.
    - *Limitations:* **Pretrained model weights are non-commercial (`CC-BY-NC-4.0`)**; heavy GPU VRAM and `fairseq2` dependency sensitivity (Windows installs can be tricky—prefer Linux/Docker/WSL2); direct S2ST bypasses user subtitle editing unless decomposed into text-reviewed stages.
12. **Licence and commercial-use considerations:**
    - **CRITICAL SPLIT LICENSE (verified directly in repo files):**
      - Code scripts: **`MIT_LICENSE`** (permissive where marked).
      - Repository/Model weights (`LICENSE`, `SEAMLESS_LICENSE`): **`Creative Commons Attribution-NonCommercial 4.0 (CC-BY-NC-4.0)`** + **`ACCEPTABLE_USE_POLICY`**.
      - **Commercial use of the pretrained weights is PROHIBITED.**
13. **Documentation links:**
    - Repository: https://github.com/facebookresearch/seamless_communication
    - Tutorial Notebook: https://github.com/facebookresearch/seamless_communication/blob/main/Seamless_Tutorial.ipynb
    - License (`CC-BY-NC-4.0`): https://github.com/facebookresearch/seamless_communication/blob/main/LICENSE
    - Acceptable Use Policy: https://github.com/facebookresearch/seamless_communication/blob/main/ACCEPTABLE_USE_POLICY

---

### 3. coqui-ai / TTS *(⚠️ Unmaintained — Use Active Fork `idiap/coqui-ai-TTS`)*

1. **Repository name:** `coqui-ai/TTS` *(Classification: Deep Learning TTS & Voice-Cloning Library — **STALE / UNMAINTAINED**, actively continued by **`idiap/coqui-ai-TTS`**)*
   > **Verified Maintenance Finding (2026-12-30):**  
   > - Original **`coqui-ai/TTS`**: `archived=False`, `46,376★`, `default_branch=dev`, `license=MPL-2.0`, **last pushed `2024-08-16`** (effectively unmaintained after Coqui shut down).  
   > - **Recommended Active Drop-In Replacement:** **[`idiap/coqui-ai-TTS`](https://github.com/idiap/coqui-ai-TTS)** (`archived=False`, `2,365★`, `default_branch=dev`, `license=MPL-2.0`, **last pushed `2026-12-23`**, PyPI package **`coqui-tts`**). Maintained by Idiap Research Institute with Python compatibility fixes, Windows/macOS wheels, voice-cloning caching (`0.27.0`), and OpenVoice/kNN-VC support (`0.25.2`)!
2. **Original GitHub URL:** https://github.com/coqui-ai/TTS  
   **Active Maintained Fork URL:** https://github.com/idiap/coqui-ai-TTS
3. **Main purpose:** Modular Python deep-learning toolkit for text-to-speech synthesis (1,100+ languages via Fairseq MMS, 17 languages in XTTS-v2 with `<200ms` streaming), multi-speaker synthesis, zero-shot voice cloning, and voice conversion (`FreeVC`, `kNN-VC`, `OpenVoice`).
4. **Important features (in active fork `idiap/coqui-ai-TTS`):**
   - **End-to-end & multilingual models:** `XTTS-v2` (17 languages, voice cloning from short reference audio), `VITS`, `YourTTS`, `Tortoise`, `Bark`, plus **~1,100 Fairseq MMS languages**.
   - **Voice conversion:** `FreeVC`, `kNN-VC`, `OpenVoice` (added in `0.25.2`).
   - **Cloned-voice caching (`0.27.0`):** Caches speaker conditioning embeddings for fast repeated dubbing turns!
   - **Prebuilt cross-platform wheels (`0.24.2+`):** Supports Linux, macOS, and Windows.
   - **Dataset analysis & fine-tuning recipes** (`recipes/`).
5. **Technologies and frameworks:** Python, PyTorch, `coqui-tts` (replaces unmaintained `TTS` PyPI package), Docker (`dockerfiles/`), TensorBoard, ReadTheDocs.
6. **Installation instructions:** *(use the maintained `coqui-tts` package, NOT the stale `TTS` package!)*
   ```bash
   # Recommended actively maintained Idiap fork:
   pip install coqui-tts

   # Legacy unmaintained original (NOT recommended for new projects):
   # pip install TTS
   ```
7. **API and integration information:**
   - Python API: `from TTS.api import TTS` — initialize pretrained model (`TTS("...")`), inspect available speakers/languages, and call `tts_to_file(text=..., speaker=..., speaker_wav=..., language=..., file_path=...)`.
   - CLI: `tts --list_models`, `tts --text "..." --model_name ... --out_path out.wav`.
   - For multi-turn dubbing, cache speaker embeddings (per Idiap `0.27.0` cloning docs) instead of re-encoding reference audio on every line!
8. **Important folders and files (`idiap/coqui-ai-TTS`):**
   - `TTS/` (models, vocoders, vc, api, utils, `.models.json`)
   - `recipes/`, `notebooks/`, `docs/`, `dockerfiles/`, `scripts/`, `tests/`
   - `AI_POLICY.md`, `CONTRIBUTING.md`, `LICENSE.txt` (`MPL-2.0`), `pyproject.toml`, `README.md`
9. **Best implementation examples:**
   - Multi-speaker dubbing loop mapping WhisperX `SPEAKER_00` / `SPEAKER_01` → distinct user-approved voice profiles (or consented reference WAVs), outputting normalized 24kHz/48kHz per-turn WAV chunks ready for FFmpeg alignment and muxing.
10. **How an AI agent can use it:**
    - Always install and reference **`idiap/coqui-ai-TTS` (`coqui-tts`)** while noting the historical upstream `coqui-ai/TTS` repo.
    - Present the user with **explicit voice choices** (built-in voices vs. consented reference clone) + **model license flag** before generating audio.
11. **Strengths and limitations:**
    - *Strengths:* Rich multilingual synthesis & voice conversion ecosystem, active Idiap maintenance (`2026-12-23`), cross-platform wheels, `MPL-2.0` code license, voice-cloning caching.
    - *Limitations:* Original `coqui-ai/TTS` is unmaintained (`2024-08-16`); **XTTS pretrained weights carry the non-commercial `CPML` license** (cannot be used for revenue-generating products without separate commercial rights—verify every checkpoint in `TTS/.models.json`!).
12. **Licence and commercial-use considerations:**
    - **Toolkit Code:** `MPL-2.0` (commercial use **allowed**; modifications to MPL-covered files must be disclosed under MPL-2.0).
    - **XTTS-v1 / XTTS-v2 Pretrained Weights:** **`CPML` (Coqui Public Model License) — NON-COMMERCIAL ONLY.** Revenue-generating/commercial dubbing requires training your own model on permissive data or switching to a commercially licensed TTS engine/voice model (e.g., commercial API or permissively licensed weights).
13. **Documentation links:**
    - Active Fork Repository: https://github.com/idiap/coqui-ai-TTS
    - Active Fork Docs: https://coqui-tts.readthedocs.io/en/latest/
    - Voice Cloning Cache Docs: https://coqui-tts.readthedocs.io/en/latest/cloning.html
    - Original (Unmaintained) Repo: https://github.com/coqui-ai/TTS

---

## C. Agent Skill Instructions — The 12-Step User-Controlled Dubbing Workflow

### 1. When to Activate This Skill
Activate whenever a user asks to transcribe video/audio, generate subtitles (`.srt`/`.vtt`), diarize speakers, translate dialogue, clone voices (with consent), or automatically dub audio/video into additional languages.

### 2. Mandatory 12-Step User-Controlled Pipeline
**NEVER jump straight from raw video to final dubbed MP4 without user checkpoints!**

| Step | Stage | Primary Tool / Action | Human Checkpoint |
| --- | --- | --- | --- |
| **1** | **Upload video/audio** | Validate format, duration, sample rate, audio track via `ffprobe`; extract clean mono 16kHz WAV for ASR and preserve original background/music if available | Confirm commercial vs. non-commercial use & consent |
| **2** | **Detect original language** | Run `whisperX` language detection | Confirm detected language (override if code-switched/wrong) |
| **3** | **Transcribe speech** | Run `whisperX` (`faster-whisper` + VAD + forced alignment + optional `pyannote` diarization) | — |
| **4** | **Generate synchronised subtitles** | Export source `.SRT`/`.VTT`/`.JSON` with word-level timestamps & speaker labels | — |
| **5** | **Allow subtitle editing** | Present clean transcript/SRT for corrections (proper nouns, acronyms, jargon, speaker assignments) | **PAUSE — User edits/approves source subtitles** |
| **6** | **Select target languages** | Present supported language list (flagging commercial license status of each translator/TTS option) | **PAUSE — User selects target language(s)** |
| **7** | **Translate dialogue** | Translate approved segments per turn using **duration-aware phrasing** (target similar syllable/reading length to original window!) via Seamless `T2TT` *(non-commercial)* or commercially cleared NMT/LLM | Allow glossary/translation review |
| **8** | **Select available voice** | Map each `SPEAKER_XX` to an available preset voice or **consented** reference sample (explicitly disclosing license, e.g., `CPML` non-commercial warning) | **PAUSE — User selects voices & confirms consent** |
| **9** | **Generate dubbed audio** | Synthesize per-segment WAVs (`idiap/coqui-ai-TTS` / `coqui-tts`, cached speaker embeddings, or cleared commercial TTS) | — |
| **10** | **Synchronise audio & subtitles** | Fit each dubbed segment into its original time slot (gentle time-stretch within `0.88×–1.18×` — never chipmunk speech!), rebuild synced target `.SRT`/`.VTT`, loudness-normalize (`-14 LUFS` / `-16 LUFS` web), optionally duck original audio bed | — |
| **11** | **Generate preview** | Render a short preview clip (e.g., 20–45s containing speaker switches) or draft muxed video | **PAUSE — User approves pacing, pronunciation & mix** |
| **12** | **Export final video** | Mux final video + dubbed audio track(s) + soft/burned-in subtitles via `ffmpeg`; export companion `.SRT`/`.VTT` files & attribution notes | Deliver final assets + license manifest |

### 3. Which Tools and Libraries to Select

| Stage | Non-Commercial / Research | Commercial Production Check |
| --- | --- | --- |
| Transcription + Timestamps + Diarization | `m-bain/whisperX` | `BSD-2-Clause` code; verify sub-model cards |
| Translation | `seamless_communication` (`CC-BY-NC-4.0`) | Must use commercially licensed NMT/LLM/API instead |
| TTS / Dubbing Synthesis | `idiap/coqui-ai-TTS` (`XTTS-v2` = `CPML`) | `MPL-2.0` code OK; replace `CPML` weights with commercially licensed voices/API |
| Media Demux / Time-Stretch / Mux | `ffmpeg` / `ffprobe` | Audit FFmpeg build flags (`GPL` vs `LGPL`) if redistributing binary |

### 4. How to Handle Failures
- **Subtitle/audio drift:** Never stretch beyond `~1.18×` without flagging! Instead, shorten the translated phrasing to match the segment duration naturally.
- **Wrong speaker assignment:** Let the user relabel speaker IDs inside Step 5 before voice synthesis runs (cheaper than re-synthesizing audio!).
- **Dependency/CUDA crash (`cuDNN`, `fairseq2`, Python 3.14):** Check Python version (`3.10–3.13` recommended for WhisperX), verify FFmpeg is installed, and consult `CUDNN_TROUBLESHOOTING.md`.
- **Voice quality glitches / hallucinated syllables:** Normalize punctuation, spell out acronyms/numbers, split overly long sentences, and regenerate only the flagged segment.

### 5. When Human Approval Is Required
- **Mandatory Checkpoints:** Step 5 (source subtitle review), Step 6 (target languages), Step 8 (voice selection + **explicit voice-cloning consent attestation**), and Step 11 (preview sign-off before final export).
- **Mandatory Legal Gate:** Before running Seamless or XTTS pretrained weights in *any* monetized or commercial workflow.

---

## D. Quality Standards

Full checklist: [evaluation/dubbing-quality-checklist.md](../evaluation/dubbing-quality-checklist.md)

- [ ] Source language, names, numbers, and acronyms verified in Step 5
- [ ] Word-level timestamps accurate; subtitles follow reading-speed limits (typically ≤ 17–20 CPS, max 2 lines)
- [ ] Consistent speaker labels mapped to distinct, consented voices
- [ ] Translations sound natural and fit original speaking windows without rushed chipmunk speed-up
- [ ] Clean audio levels (no clipping, jarring cuts, or drowned-out dialogue over background music)
- [ ] Preview reviewed and approved before full final export
- [ ] Code and **model weight** licenses verified for target use (commercial vs. non-commercial)

---

## E. Practical Examples

### Example 1 — Multilingual Tutorial Dubbing (Non-Commercial Demo)
**User prompt:** *"Dub my 3-minute English coding tutorial into Spanish and Hindi with synced subtitles."*

**Agent workflow:**
1. Inspect video via `ffprobe`; confirm non-commercial/personal demo vs. commercial course (**critical** before choosing Seamless/XTTS!).
2. Run `whisperX` → export English `.srt` + word-level `.json` with detected speaker(s).
3. Present transcript for **Step 5 edit** (catching terms like `FastAPI`, `PostgreSQL`, `OAuth`).
4. Translate reviewed segments into Spanish & Hindi with concise, natural phrasing matching original time windows.
5. Present voice options + consent check (**Step 8**), generate dubbed WAVs via `coqui-tts` (`idiap/coqui-ai-TTS`), align/normalize with FFmpeg, generate 30s previews (**Step 11**), then export final multi-track `MP4` + `.srt`/`.vtt` files (**Step 12**).

### Example 2 — Commercial Product Video Localization
**User prompt:** *"We want to dub paid SaaS product demos into French and German for our customers."*

**Agent workflow:**
1. **Flag license gate immediately:** `whisperX` (`BSD-2-Clause`) is suitable for transcription/alignment (after checking sub-model cards), but **do NOT use `seamless_communication` (`CC-BY-NC-4.0`) or `XTTS-v2` (`CPML`) weights** for commercial SaaS!
2. Execute Steps 1–5 with `whisperX` + user subtitle review, and recommend commercially licensed translation + commercial TTS voice providers (with voice consent) for Steps 7–9.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="06-payment-gateway-integration.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/dubbing-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; End →</p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
