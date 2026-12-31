<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-01-image.svg" alt="Skill 01 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/image-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/image-generation/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 01 — High-Quality AI Image Generation

> **Category ID:** `01-image-generation`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 1 Framework / Local Inference Engine · 1 Core Library · 1 Community Agent Skills & CLI Toolkit  
> **Companion Checklist:** [image-quality-checklist.md](../evaluation/image-quality-checklist.md) · **Examples:** [examples/image-generation/](../examples/image-generation/)

---

## A. Category Overview

### Purpose
Equip an AI agent to plan, execute, automate, edit, upscale, and visually evaluate high-resolution image generation pipelines—choosing appropriately between server-based visual node graphs (**ComfyUI**), programmatic Python inference pipelines (**Hugging Face Diffusers**), and zero-server skills-first CLI automation (**comfy-agent-tools**).

### What the AI Agent Should Be Capable Of Doing
- **High-quality text-to-image generation** across diffusion and Diffusion Transformer (DiT) architectures with controlled resolution, aspect ratio, sampler, step count, CFG scale, and deterministic seeds.
- **Image editing and enhancement**: image-to-image restyling, masked inpainting/outpainting, reference-guided editing (e.g., Qwen Image Edit 2511 in `comfy-agent-tools`), background replacement, and relighting.
- **Composition, lighting, and typography direction**: translating vague user ideas into structured visual briefs covering subject framing, camera lens cues, lighting ratios, color harmony, negative space, and exact quoted text rendering (e.g., Ideogram 4 structured prompting where supported).
- **Prompt engineering**: crafting architecture-appropriate prompts (natural-language captions for modern DiT/VLM-conditioned models vs. weighted tag prompts for SDXL/anime checkpoints) and avoiding buzzword spam.
- **Model and workflow selection**: selecting checkpoints, LoRAs, ControlNets, VAEs, text encoders, and precision formats (`bf16`, `fp16`, `fp8`, `INT4`) based on VRAM, speed, style, and license constraints.
- **Image upscaling**: latent upscaling, tiled pixel upscaling (e.g., `4x-ClearRealityV1.pth` or NVIDIA RTX VSR profiles), and post-upscale detail refinement without halos or melted text.
- **API and local runtime integration**: submitting headless JSON workflow graphs to ComfyUI's server API, writing clean `DiffusionPipeline` Python services, or invoking `comfy-agent-tools` CLIs via `uv`.
- **Generation quality evaluation**: inspecting output images via vision-language models (e.g., Qwen3-VL 2B Instruct in `comfy-imagedescribe`) or structured visual QA checklists before delivering to users.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | User creative brief, target aspect ratio/resolution, style references or source images, text-in-image requirements, hardware constraints (GPU/VRAM/MPS/CPU), licensing constraint (commercial vs. personal/research), optional existing ComfyUI API-format JSON workflow |
| **Output** | Generated image file(s) (`PNG`/`WEBP`), reproducible workflow/script (`workflow_api.json` or `.py`), generation metadata (model ID, license, seed, sampler, steps, prompt), optional upscale pass, and brief visual QA report |

### Important Limitations
- **Hardware & VRAM:** High-resolution modern diffusion/DiT models require substantial GPU memory; CPU inference is orders of magnitude slower.
- **Model weights are NOT bundled in code repos:** Repositories provide execution engines, pipelines, and CLIs—users must download weights separately and check Hugging Face / Civitai gating tokens (`HF_TOKEN`, `CIVITAI_API_TOKEN`) and individual model licenses.
- **Typography & anatomy:** Not all base models render multi-word typography, hands, or exact brand logos reliably; choose typography-capable models or composite exact logos/text post-generation.
- **Licensing split:** Engine licenses (GPL-3.0, Apache-2.0, MIT) are legally distinct from checkpoint, LoRA, VAE, and partner API output terms.

---

## B. Three GitHub Repositories

### 1. Comfy-Org / ComfyUI

1. **Repository name:** `Comfy-Org/ComfyUI` *(Classification: Framework / Local Node-Graph Server & Execution Engine)*
2. **Original GitHub URL:** https://github.com/Comfy-Org/ComfyUI
3. **Main purpose:** A modular, node-graph-based diffusion model GUI, backend, and execution engine supporting complex local image, video, audio, and 3D generation workflows.
4. **Important features:**
   - Directed acyclic graph (DAG) execution engine (`execution.py`) with smart caching—only modified downstream nodes re-execute.
   - Asynchronous HTTP/WebSocket server (`server.py`, `api_server/`, `openapi.yaml`) for headless workflow submission and progress streaming.
   - Broad architecture support, LoRA/ControlNet/IP-Adapter chaining, quantization guides (`QUANTIZATION.md`), and partial offloading for lower-VRAM GPUs.
   - Extensible `custom_nodes/` ecosystem, reusable `blueprints/`, `comfy_extras/`, and `comfy_api_nodes/` for partner integrations.
   - API-format workflow export (`default_workflow.json` and `script_examples/`) separating visual UI layout from headless execution payloads.
5. **Technologies and frameworks:** Python, PyTorch, CUDA / ROCm / MPS / XPU, SQLite/Alembic (`alembic_db/`), OpenAPI (`openapi.yaml`), JSON workflow graphs, WebSockets.
6. **Installation instructions:** *(verified repo layout — exact PyTorch wheel depends on your GPU platform; consult official README)*
   ```bash
   git clone https://github.com/Comfy-Org/ComfyUI.git
   cd ComfyUI
   # Install platform-appropriate PyTorch first, then:
   pip install -r requirements.txt
   python main.py
   ```
   Optional shared model paths can be configured by copying `extra_model_paths.yaml.example` to `extra_model_paths.yaml`.
7. **API and integration information:**
   - Local server defaults to port `8188`; headless automation submits **API-format** JSON workflow graphs to the `/prompt` endpoint and monitors completion/outputs over WebSocket and history endpoints (documented via `openapi.yaml` and `script_examples/`).
   - `AGENTS.md` and `agent_requirements.txt` exist in the repository root for agent-assisted development workflows.
8. **Important folders and files:**
   - `main.py`, `server.py`, `execution.py`, `nodes.py`, `node_helpers.py`, `folder_paths.py`, `protocol.py`
   - `comfy/`, `comfy_api/`, `comfy_api_nodes/`, `comfy_config/`, `comfy_execution/`, `comfy_extras/`
   - `api_server/`, `app/`, `blueprints/`, `custom_nodes/`, `models/`, `input/`, `output/`, `script_examples/`
   - `openapi.yaml`, `default_workflow.json`, `extra_model_paths.yaml.example`, `QUANTIZATION.md`, `requirements.txt`, `agent_requirements.txt`, `AGENTS.md`, `docs/`
9. **Best implementation examples:**
   - Reference headless API client scripts inside `script_examples/` in the repository.
   - Parameterized workflow templates separating editable inputs (prompt, seed, width, height, checkpoint name, LoRA strength) from fixed graph topology.
   - See [examples/image-generation/](../examples/image-generation/) for a structured brief-to-workflow planning pattern.
10. **How an AI agent can use it:**
    - Treat ComfyUI as the **production graph execution backend** when a task requires multi-stage pipelines (e.g., base generation → ControlNet composition → regional detailer → upscale → face/text refinement).
    - Inspect the target server's installed nodes and model files before injecting node names or checkpoint filenames into an API-format JSON payload.
    - Never assume a third-party custom node is installed; validate dependencies or fall back to core nodes.
11. **Strengths and limitations:**
    - *Strengths:* Largest visual-workflow ecosystem (153,965★, pushed `2026-12-30`, default branch `master`), fast day-zero model support, node-level caching, headless OpenAPI spec, fine-grained VRAM offloading.
    - *Limitations:* Steep graph JSON verbosity, custom-node version fragility, requires running/managing a server process unless wrapped by an embedded library like `comfy-diffusion`.
12. **Licence and commercial-use considerations:**
    - **Core repository:** `GPL-3.0` (copyleft). Using the unmodified server/API to generate images is permitted, but distributing modified ComfyUI source code triggers GPL-3.0 source-disclosure obligations.
    - **Workflow JSON templates** (e.g., separate `Comfy-Org/workflow_templates` repo) are typically MIT.
    - **Custom nodes & model weights:** Each carries its **own independent license**—always audit every checkpoint, LoRA, upscaler, and custom node before commercial deployment.
13. **Documentation links:**
    - Repository: https://github.com/Comfy-Org/ComfyUI
    - OpenAPI Spec: https://github.com/Comfy-Org/ComfyUI/blob/master/openapi.yaml
    - Quantization Guide: https://github.com/Comfy-Org/ComfyUI/blob/master/QUANTIZATION.md
    - Script Examples: https://github.com/Comfy-Org/ComfyUI/tree/master/script_examples
    - Official Docs: https://docs.comfy.org/

---

### 2. huggingface / diffusers

1. **Repository name:** `huggingface/diffusers` *(Classification: Core Python Library / Inference & Training Framework)*
2. **Original GitHub URL:** https://github.com/huggingface/diffusers
3. **Main purpose:** Hugging Face's go-to Python library for pretrained diffusion models across image, audio, and video generation, editing, and fine-tuning (LoRA, DreamBooth, ControlNet).
4. **Important features:**
   - Unified `DiffusionPipeline.from_pretrained()` API bundling text encoders, UNets/DiTs, VAEs, and schedulers.
   - Task-specific pipelines for text-to-image, image-to-image, inpainting, upscaling, and control-guided generation.
   - Modular optimization hooks: dtype selection (`torch.float16`, `torch.bfloat16`), hardware accelerators (`cuda`, `mps`, `xpu`, `cpu`), memory offloading, quantization, and `torch.compile`.
   - Native Hugging Face Hub integration and extensive `examples/` scripts for fine-tuning and inference.
   - Includes `.claude-plugin/`, `AGENTS.md`, and `CLAUDE.md` in the repository root.
5. **Technologies and frameworks:** Python, PyTorch, Hugging Face `transformers`, `accelerate`, `safetensors`, `peft`, CUDA/ROCm/MPS/XPU.
6. **Installation instructions:**
   ```bash
   # Recommended pip install with PyTorch + Transformers
   pip install --upgrade diffusers["torch"] transformers

   # Conda alternative (community-maintained)
   conda install -c conda-forge diffusers

   # From source (bleeding-edge main)
   pip install accelerate
   pip install git+https://github.com/huggingface/diffusers
   ```
7. **API and integration information:**
   ```python
   import torch
   from diffusers import DiffusionPipeline

   pipeline = DiffusionPipeline.from_pretrained(
       "stable-diffusion-v1-5/stable-diffusion-v1-5",
       dtype=torch.float16,
   )
   pipeline.to("cuda")
   image = pipeline("An image of a squirrel in Picasso style").images[0]
   image.save("squirrel.png")
   ```
   *(Verified directly from official `huggingface/diffusers` documentation pattern.)*
8. **Important folders and files:**
   - `src/diffusers/` (pipelines, models, schedulers, loaders, utils)
   - `examples/` (training, LoRA, DreamBooth, ControlNet, inference scripts)
   - `docs/`, `scripts/`, `benchmarks/`, `docker/`, `tests/`, `utils/`
   - `PHILOSOPHY.md`, `SECURITY.md`, `pyproject.toml`, `AGENTS.md`, `CLAUDE.md`, `.claude-plugin/`
9. **Best implementation examples:**
   - Official quickstart text-to-image pipeline shown above.
   - Fine-tuning and LoRA recipes in `examples/` on GitHub.
   - Building clean FastAPI/worker microservices that expose deterministic seed + pipeline parameters without GUI overhead.
10. **How an AI agent can use it:**
    - Prefer `diffusers` when the user wants **clean, version-controlled Python code**, custom microservice APIs, batch generation jobs, reproducible ML experiments, or LoRA/fine-tuning pipelines.
    - Check the target Hugging Face model card for exact pipeline class, recommended `dtype`, gated-repo requirements (`HF_TOKEN`), and license before writing code.
    - Keep pipeline instantiation cached outside per-request loops to avoid reloading multi-GB weights.
11. **Strengths and limitations:**
    - *Strengths:* Permissive Apache-2.0 license, clean Pythonic API, massive community (35,212★, pushed `2026-12-30`, default branch `main`), first-class training/fine-tuning ecosystem, rock-solid Hub interoperability.
    - *Limitations:* Lower-level visual experimentation than node graphs; some brand-new community checkpoints ship as ComfyUI workflows before getting native `diffusers` pipelines.
12. **Licence and commercial-use considerations:**
    - **Library code:** `Apache-2.0` (commercial use, modification, and redistribution permitted with notice/attribution).
    - **Pretrained weights:** Governed individually by each model card on Hugging Face Hub (e.g., CreativeML Open RAIL-M, Apache-2.0, non-commercial research licenses). Always verify the specific checkpoint license!
13. **Documentation links:**
    - Repository: https://github.com/huggingface/diffusers
    - Official Docs: https://huggingface.co/docs/diffusers/index
    - Installation Guide: https://huggingface.co/docs/diffusers/installation
    - Pipelines Guide: https://huggingface.co/docs/diffusers/using-diffusers/loading
    - Optimizations: https://huggingface.co/docs/diffusers/optimization/fp16

---

### 3. quinteroac / comfy-agent-tools

1. **Repository name:** `quinteroac/comfy-agent-tools` *(Classification: Community Agent Skills & Python CLI Toolkit)*
2. **Original GitHub URL:** https://github.com/quinteroac/comfy-agent-tools
3. **Main purpose:** Skills-first local media generation toolkit backed by `comfy-diffusion` (which vendors ComfyUI runtime pieces as importable Python pipelines), giving AI agents direct CLIs for local image, video, and music generation **without launching a ComfyUI server or web UI**.
4. **Important features:**
   - **13 modular agent skills** under `skills/` including `comfy-imagegen`, `comfy-imagedescribe`, `comfy-videogen`, `comfy-minimax-modal`, `comfy-bernini-videoedit`, `comfy-motion-track-control`, `comfy-musicgen`, `comfy-media`, `comfy-model-onboarding`, `comfy-model-downloader`, `comfy-lora-onboarding`, and `comfy-tools-setup`.
   - **`comfy-imagegen`:** Image generation, Ideogram 4 structured prompting, Krea2 Turbo (FP8/INT4), Qwen Image Edit 2511 editing, ClearReality & NVIDIA RTX upscaling, and optional remote APIs (Grok Imagine, Atlas Cloud, MuAPI).
   - **`comfy-imagedescribe`:** Local Qwen3-VL 2B Instruct captioning, tagging, and **visual QA** of generated outputs.
   - **On-demand model management (`comfy-models`):** Capability-based profiles (`imagegen.generate`, `imagegen.edit`, `imagegen.upscale`, `imagegen.ideogram4-generate`, `imagegen.krea2-generate`, `imagegen.rtx-upscale`), `--dry-run` downloads, validation, and no unsolicited bulk weight downloads.
   - Optional remote GPU execution on Modal (`modal_minimax.py`).
5. **Technologies and frameworks:** Python, `uv`, `comfy-diffusion[video,audio]` (`v2.6.0`), `comfy-kitchen>=0.2.26`, Agent Skills Markdown (`SKILL.md`), safetensors, optional Modal/Hugging Face/Civitai tokens.
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   # Skills-first installation (recommended)
   npx skills add quinteroac/comfy-agent-tools

   # Bootstrap Python CLIs via uv
   uv tool install git+https://github.com/quinteroac/comfy-agent-tools

   # Upgrade later
   uv tool upgrade comfy-agent-tools

   # Initialize and validate local model config (ask user for models_dir first!)
   comfy-models init
   comfy-models set-models-dir <models_dir>
   comfy-models validate
   comfy-models show

   # On-demand dry-run + approved download
   comfy-models download imagegen.generate --dry-run
   comfy-models download imagegen.generate --yes
   ```
   Local checkout dev mode: `uv sync --extra dev` then `uv run comfy-models validate`.
7. **API and integration information:**
   - Default capability profile mapping (from `.comfy-agent-tools.json` or built-in defaults):
     - `imagegen.generate` → `anima-base` (`anima`)
     - `imagegen.edit` → `qwen-edit2511` (`qwen-image-edit`)
     - `imagegen.upscale` → `clear-reality` (`upscale-model`)
     - `imagegen.ideogram4-generate` → `ideogram4-fp8` (`ideogram4`)
     - `imagegen.krea2-generate` → `krea2-turbo` (`krea2`)
     - `imagegen.rtx-upscale` → `rtx-vsr` (`rtx-vsr`)
   - Remote API profiles (`grok-imagine-api`, `atlascloud-image-api`, `muapi-image-api`) use provider credentials instead of local weights.
   - Local weights are read from user-configured `models_dir` (example path `/mnt/models/comfyui`; never hardcode without asking the user).
8. **Important folders and files:**
   - `skills/` (13 installable skill folders: `comfy-imagegen`, `comfy-imagedescribe`, `comfy-tools-setup`, `comfy-model-downloader`, `comfy-model-onboarding`, `comfy-lora-onboarding`, `comfy-media`, `comfy-videogen`, `comfy-musicgen`, `comfy-minimax-modal`, `comfy-minimax-videogen`, `comfy-bernini-videoedit`, `comfy-motion-track-control`)
   - `comfy_agent_tools/` (`__init__.py`, `cli/`, `downloads.py`, `imagedescribe/`, `imagegen/`, `loras.py`, `media.py`, `media_static/`, `modal_minimax.py`, `musicgen/`, `profiles.py`, `videogen/`)
   - `modal/`, `scripts/`, `tests/`, `pyproject.toml`, `uv.lock`, `AGENTS.md`, `CHANGELOG.md`
9. **Best implementation examples:**
   - Skills-first workflow: agent installs skills → runs `comfy-tools-setup` → validates models → runs `comfy-imagegen` → inspects result with `comfy-imagedescribe` for automated visual QA.
   - Dry-run before download: `comfy-models download imagegen.generate --dry-run` to show exact disk impact before asking approval.
10. **How an AI agent can use it:**
    - Ideal bridge when an autonomous coding/media agent needs **repeatable local generation via shell CLI** without maintaining a long-lived ComfyUI HTTP server.
    - Pair generation with `comfy-imagedescribe` for a self-checking loop (generate → caption/critique → refine prompt or seed → upscale).
    - Always ask the user for `models_dir` and get explicit approval before downloading multi-GB model files or calling paid remote APIs.
11. **Strengths and limitations:**
    - *Strengths:* Explicitly designed for AI agents (`AGENTS.md`, `SKILL.md`, `uv` packaging), no ComfyUI server process required, built-in VLM QA (`comfy-imagedescribe`), MIT licensed, actively updated (`2026-09-28`).
    - *Limitations:* Small early-stage community project (4★ on GitHub as of `2026-12-30`) — verify pinning and inspect scripts before enterprise adoption; depends on `comfy-diffusion` upstream version alignment (`v2.6.0`).
12. **Licence and commercial-use considerations:**
    - **Repository code:** `MIT` (permissive).
    - **Underlying runtime & model weights:** Verify `comfy-diffusion`'s vendored ComfyUI components (GPL-3.0 upstream considerations if redistributing) and every downloaded model checkpoint/LoRA/API provider's terms of service separately.
13. **Documentation links:**
    - Repository: https://github.com/quinteroac/comfy-agent-tools
    - README & Profiles: https://github.com/quinteroac/comfy-agent-tools/blob/main/README.md
    - Agent Instructions: https://github.com/quinteroac/comfy-agent-tools/blob/main/AGENTS.md
    - Underlying Runtime: https://github.com/quinteroac/comfy-diffusion

---

## C. Agent Skill Instructions

### 1. When to Activate This Skill
Activate when the user requests creating, editing, restyling, inpainting, upscaling, captioning, or building an automated pipeline/API for raster images or visual brand assets.

### 2. How to Understand User Requirements
Extract and confirm before executing:
- **Subject & narrative:** What must appear, and what must *not* appear?
- **Exact text / branding:** Any literal text, logos, or labels (specify verbatim in quotes)?
- **Output specs:** Aspect ratio (16:9, 4:5, 1:1, 9:16), final pixel dimensions, format (`PNG`/`WEBP`), batch count.
- **Commercial vs. personal use:** Determines which model weights and APIs are legally permissible.
- **Environment:** Local GPU (VRAM), cloud GPU, Apple Silicon, or remote API credentials.

### 3. How to Plan the Task
1. Select the **execution tier**:
   - Quick repeatable CLI + agentic QA → `quinteroac/comfy-agent-tools`
   - Clean Python microservice / fine-tuning / Hub model → `huggingface/diffusers`
   - Complex multi-node visual graph / ControlNet / LoRA stack → `Comfy-Org/ComfyUI`
2. Design the **structured prompt** (subject → action/pose → setting → framing/lens → lighting/mood → palette/materials → exact typography if supported → negative constraints).
3. Select the **model & precision** matching hardware and license.
4. Plan **post-processing**: editing pass (if needed) → upscaling pass → visual QA pass.

### 4. Which Tools and Libraries to Select

| Scenario | Recommended Primary | Supporting |
| --- | --- | --- |
| Agent-driven local CLI generation + QA | `comfy-agent-tools` | `comfy-imagedescribe` |
| Python web API / batch worker / LoRA training | `huggingface/diffusers` | `torch`, `accelerate`, `safetensors` |
| Multi-stage node graph (ControlNet + detailer + upscale) | `Comfy-Org/ComfyUI` | `openapi.yaml`, API-format JSON |
| Product/poster with exact text | Typography-capable model (e.g., Ideogram 4 profile) | Post-composite vector text if critical |

### 5. How to Execute the Workflow
1. **Preflight check:** Verify runtime, GPU availability, model directory, and installed nodes/packages.
2. **Dry-run downloads/costs:** Show required disk space or API cost estimate before pulling weights.
3. **Draft pass:** Generate low/moderate resolution candidates first (e.g., 2–4 seeds) to lock composition and lighting.
4. **Edit/refine pass:** Fix minor defects via inpainting or image-edit profile rather than rerolling from scratch.
5. **Upscale pass:** Apply upscale profile (`4x-ClearRealityV1.pth`, RTX VSR, or latent upscaler) to reach delivery resolution.
6. **Record metadata:** Save exact prompt, seed, model name, license, dimensions, and script/workflow JSON.

### 6. How to Validate the Result
- Inspect visually (or via `comfy-imagedescribe` / multimodal vision tool) against [image-quality-checklist.md](../evaluation/image-quality-checklist.md).
- Verify resolution, aspect ratio, color balance, anatomy, fingers/faces, reflections, text spelling, edge artifacts, and brand compliance.
- Confirm file opens cleanly and is saved in the requested path/format.

### 7. How to Handle Failures
- **CUDA OOM / low VRAM:** Enable model CPU offload / sequential offload, lower batch size, use quantized weights (`fp8`/`INT4`), or generate at base resolution + tiled upscale.
- **Missing model or gated repo:** Do not silently substitute a non-commercial model; ask for `HF_TOKEN`/`CIVITAI_API_TOKEN` or present licensed alternatives.
- **Bad text or distorted anatomy:** Switch to a typography-capable model, use inpainting on the affected region, or recommend overlaying crisp vector typography during layout design.
- **Timeout or server crash:** Log the exact node/step that failed, check ComfyUI logs or Python traceback, and retry with validated inputs.

### 8. When Human Approval Is Required
- Before **downloading multi-GB model weights** or modifying `models_dir`.
- Before **installing system packages** or custom third-party ComfyUI nodes (arbitrary Python execution risk).
- Before **calling paid remote APIs** (Grok Imagine, Atlas Cloud, MuAPI, Modal GPUs, cloud inference).
- Before using **non-commercial or uncertain-license model weights** in commercial work.

---

## D. Quality Standards

Summary rubric (full scoring checklist in [evaluation/image-quality-checklist.md](../evaluation/image-quality-checklist.md)):

- [ ] Matches brief subject, mood, aspect ratio, and color palette
- [ ] Clean composition with clear focal hierarchy and intentional negative space
- [ ] Physically plausible lighting, shadows, and reflections
- [ ] Zero obvious anatomy, hand, face, or perspective distortions
- [ ] Any embedded text is 100% accurately spelled and crisp (or flagged for vector overlay)
- [ ] Upscaled cleanly with no ringing, halos, or waxy over-smoothing
- [ ] Model weight license verified compatible with intended use (commercial vs. personal)
- [ ] Reproducible metadata (seed, model, workflow/script) archived alongside output

---

## E. Practical Examples

### Example 1 — Product Hero Visual with `comfy-agent-tools`
**User prompt:** *"Generate a studio hero image for a matte-black insulated coffee tumbler on warm travertine stone with soft morning window shadows, 16:9, for our landing page."*

**Agent workflow:**
1. Confirm commercial use & local `models_dir` with the user.
2. Run `comfy-models validate`; if missing, dry-run `comfy-models download imagegen.generate --dry-run` and request approval.
3. Craft structured brief: matte-black stainless steel coffee tumbler centered slightly right (leaving left negative space for HTML hero headline!), warm travertine plinth, soft directional morning sunlight casting slatted window shadows, subtle condensation/micro-texture, 85mm product lens, clean shallow depth of field, **no baked-in text/logos**.
4. Generate draft candidates → inspect with `comfy-imagedescribe` (verify tumbler shape, shadow direction, left-side negative space).
5. Upscale selected seed → deliver final `PNG` + metadata JSON.

### Example 2 — Headless Python Batch Generator with `diffusers`
**User prompt:** *"Build a FastAPI-compatible Python script that generates deterministic 1:1 concept thumbnails with selectable seeds and caches the pipeline on GPU."*

**Agent workflow:**
1. Verify license of the user's chosen Hugging Face model ID.
2. Load `DiffusionPipeline.from_pretrained(model_id, dtype=torch.bfloat16)` once at module/startup scope and move to `"cuda"` (or `"mps"` on Apple Silicon).
3. Pass `torch.Generator(device=device).manual_seed(seed)` per request.
4. Catch OOM exceptions cleanly, log parameters, and return image path + metadata.

### Example 3 — Multi-Stage Graph via `Comfy-Org/ComfyUI` API
**User prompt:** *"Automate generating 10 interior design variations from one room sketch using our existing ComfyUI server."*

**Agent workflow:**
1. Query the user's server (`openapi.yaml` schema) to confirm available nodes and checkpoints.
2. Load the user's **API-format** JSON graph (never the visual UI JSON format).
3. Programmatically update prompt text, input sketch filename, and seed for each variation before POSTing to `/prompt` and awaiting completion via WebSocket.
4. Save outputs indexed by variation ID and run QA inspection across all 10 renders.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center">← Start &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/image-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="02-ui-ux-planning.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
