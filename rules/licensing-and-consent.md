# Rule — Licensing & Voice Consent

1. **Always separate code licenses from AI model weight licenses:**
   - `Comfy-Org/ComfyUI`: **`GPL-3.0`** copyleft core; checkpoints, LoRAs, and custom nodes carry independent licenses.
   - `huggingface/diffusers`: **`Apache-2.0`** code; check every Hugging Face model card separately.
   - `facebookresearch/seamless_communication`: `MIT` code scripts, **`CC-BY-NC-4.0` pretrained weights (NO commercial use!)**.
   - `coqui-ai/TTS` (**unmaintained since `2024-08-16`**) → always use active fork **`idiap/coqui-ai-TTS`** (`coqui-tts`, `MPL-2.0` code); **XTTS pretrained weights remain `CPML` (NO commercial use!)**.
2. **Explicit voice consent:** Never clone, mimic, or synthesize an identifiable person's voice without verifiable, documented consent.
3. **Preserve attribution:** Retain original `LICENSE` files and `SOURCE_MANIFEST.json` inside every redistributed folder.
4. **No copyright cloning:** In UI/UX reference-to-implementation workflows, extract structural layout grammar — never copy protected logos, photos, or proprietary assets.
