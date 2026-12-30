# Image Quality Evaluation Checklist

Use this checklist before delivering any generated, edited, or upscaled image asset.  
**Related Skill:** [01-image-generation.md](../skills/01-image-generation.md)

## 1. Brief & Composition Alignment
- [ ] Matches requested subject, mood, style, and narrative accurately
- [ ] Exact requested aspect ratio and pixel dimensions (no accidental cropping)
- [ ] Intentional focal hierarchy and clean negative space (especially for hero text overlays)
- [ ] Perspective, horizon line, and depth-of-field look natural

## 2. Lighting, Color & Material Realism
- [ ] Consistent light direction, shadow softness, and specular highlights
- [ ] Color palette matches brand/brief requirements without muddy casts or blown highlights
- [ ] Surface textures (skin, fabric, glass, metal, stone) look physically plausible

## 3. Defects, Anatomy & Typography
- [ ] Zero distorted hands, extra fingers, asymmetrical eyes, or impossible geometry
- [ ] Zero distracting background artifacts, warped text-like gibberish, or floating objects
- [ ] Any requested literal text/label is **100% accurately spelled** and legible (otherwise flagged for vector overlay)
- [ ] Clean edges around edited/inpainted/masked boundaries (no visible halo or seam)

## 4. Upscaling & Technical Hygiene
- [ ] Upscaled cleanly with sharp natural detail (no ringing, oversharpening, or plastic smoothing)
- [ ] Output format matches brief (`PNG`/`WEBP`) and opens cleanly without corruption
- [ ] File size appropriate for delivery target (web hero vs. print asset)

## 5. Reproducibility, Licensing & Approval
- [ ] Metadata saved alongside asset: model ID, checkpoint/LoRA versions, seed, sampler/steps, prompt, dimensions
- [ ] Workflow file (`workflow_api.json` or Python script) archived for reruns
- [ ] **Model weight, LoRA, and custom-node licenses verified** for intended commercial/non-commercial use
- [ ] Explicit user approval obtained before downloading large weights or calling paid remote APIs

## Pass / Fail Decision
- **PASS:** All items checked (or documented vector-text note accepted by user).
- **REVISE:** Minor localized flaw → run targeted inpainting/edit rather than blind reroll.
- **REJECT:** Wrong license, severe distortion, or brief mismatch → re-plan model/prompt and regenerate.
