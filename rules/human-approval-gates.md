# Human Approval Gates (Mandatory Pauses)

An agent operating under **Ultimate-AI-Agent-Skills** MUST stop and obtain explicit user approval before crossing any gate below:

| Domain | Gate — STOP & Ask First |
| --- | --- |
| **01 Image Generation** | Downloading multi-GB weights, modifying `models_dir`, installing custom third-party ComfyUI nodes, calling paid remote APIs (Gemini/Grok/Atlas/MuAPI/Modal), or using non-commercial weights in commercial work. |
| **02 UI/UX Planning** | **Hard Stop after Step 10:** Do NOT write production frontend code until project intent, users, requirements, IA, flows, design tokens, and wireframes/hi-fi concepts are approved. |
| **03 Web Animations** | Adding smooth scrolling (`lenis`) to dense admin/data dashboards, introducing heavy WebGL/3D scenes, or migrating an existing `framer-motion` codebase to `motion/react`. |
| **04 / 05 Presentations** | Overwriting an original user `.pptx`/`.potx` template, executing untrusted `.ipynb` notebooks (`nbconvert --execute`), inserting unverified business metrics, or switching editable `.pptx` to image-flattened export. |
| **06 Payments** | **Every money-moving action** (capture, refund, payout, instant settlement, revoke token, live payment link), switching `test` → `live` keys, or editing production pricing/tax logic. |
| **07 Subtitles & Dubbing** | Mandatory user checkpoints at **Step 5** (edit source subtitles), **Step 6** (select target languages), **Step 8** (select voice + **voice-cloning consent attestation**), **Step 11** (approve preview), and before using **any non-commercial weights** (`CC-BY-NC-4.0`, `CPML`). |
