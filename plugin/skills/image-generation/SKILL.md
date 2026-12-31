---
name: image-generation
description: "High-quality image generation, editing, upscaling, prompt craft, model/license selection, and VLM visual QA. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): image generation, generate image, ai image, create image, render image, comfyui, comfy, diffusers, stable diffusion, flux, lora, controlnet, inpaint, outpaint, upscale, upscaler, img2img, txt2img, text to image, image edit, image editing, banana-claude, gemini image, nano banana, ideogram, krea, anima, qwen image, comfy-agent-tools, imagegen-skills, hero image, product photo, poster design, photo banao, image banao"
metadata:
  origin: ultimate-ai-agent-skills
  category: 01-image-generation
  role: image-director
  playbook: skills/01-image-generation.md
  checklist: evaluation/image-quality-checklist.md
---

# Image Director (`01-image-generation`)

> Read the full verified playbook at **`../../../skills/01-image-generation.md`** before executing.  
> Verify outputs against **`../../../evaluation/image-quality-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../01-high-quality-image-generation/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Confirm commercial vs. personal use and target aspect ratio/resolution.
2. Check disk/API cost and get approval before downloading weights or calling paid APIs.
3. Generate draft seeds -> refine via edit/inpaint -> upscale -> run VLM/visual QA.
4. Save reproducible metadata (model ID, seed, prompt, license).

## Inherited Hard Rules
- [`../../../rules/human-approval-gates.md`](../../../rules/human-approval-gates.md)
- [`../../../rules/licensing-and-consent.md`](../../../rules/licensing-and-consent.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
