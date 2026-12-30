"""
Reference Pattern: Deterministic Image Generation with Hugging Face Diffusers
Source: https://github.com/huggingface/diffusers (Apache-2.0)

Before running:
1. Verify the LICENSE of your chosen Hugging Face model card (commercial vs. NC).
2. Install: pip install --upgrade "diffusers[torch]" transformers accelerate
3. Run on GPU ("cuda"), Apple Silicon ("mps"), or CPU (slow).
"""

from pathlib import Path
import json
import torch
from diffusers import DiffusionPipeline


def generate_image(
    prompt: str,
    output_path: str = "output.png",
    model_id: str = "stable-diffusion-v1-5/stable-diffusion-v1-5",
    seed: int = 42,
    num_inference_steps: int = 30,
) -> dict:
    if torch.cuda.is_available():
        device, dtype = "cuda", torch.float16
    elif torch.backends.mps.is_available():
        device, dtype = "mps", torch.float16
    else:
        device, dtype = "cpu", torch.float32

    pipeline = DiffusionPipeline.from_pretrained(model_id, dtype=dtype)
    pipeline.to(device)

    generator = torch.Generator(device=device).manual_seed(seed)
    image = pipeline(
        prompt,
        num_inference_steps=num_inference_steps,
        generator=generator,
    ).images[0]

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out)

    metadata = {
        "model_id": model_id,
        "device": device,
        "dtype": str(dtype),
        "seed": seed,
        "num_inference_steps": num_inference_steps,
        "prompt": prompt,
        "output_file": str(out),
        "license_check": "VERIFY MODEL CARD LICENSE BEFORE COMMERCIAL USE",
    }
    out.with_suffix(".metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )
    return metadata


if __name__ == "__main__":
    # Example brief: leave negative space on the left for HTML hero typography
    sample_prompt = (
        "Studio product photography of a matte-black insulated coffee tumbler "
        "positioned on the right third of a warm travertine stone surface, "
        "soft directional morning window light casting slatted shadows, "
        "generous uncluttered neutral background on the left side, "
        "85mm lens, sharp texture, no text, no logos"
    )
    print(json.dumps(generate_image(sample_prompt), indent=2))
