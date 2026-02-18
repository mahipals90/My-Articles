# SDXL ComfyUI workflow (IP-Adapter reference)

This approach uses your bikini photo as a **reference image** to preserve the bikini’s **shape + color** while generating a **new photorealistic fashion model** image.

## What you need

- SDXL base model (any photorealistic SDXL checkpoint you already use)
- ComfyUI
- IP-Adapter for SDXL (IPAdapter Plus / IPAdapter SDXL nodes)
- (Optional) ControlNet OpenPose (to lock pose)

## High-level node graph

- **Load Checkpoint (SDXL)**
- **Load Image** (your bikini photo)
- **IP-Adapter (SDXL)**: feed the bikini image as the reference
- **CLIP Text Encode (positive)**
- **CLIP Text Encode (negative)**
- **Empty Latent Image** (e.g. 832x1216 or 1024x1536)
- **KSampler**
- **VAE Decode**
- **Save Image**

## Suggested settings

- **Resolution**: 832x1216 (good quality/compute) or 1024x1536
- **Steps**: 30–40
- **CFG**: 4.5–6.5
- **Sampler**: DPM++ 2M SDE Karras (or your preferred)
- **IP-Adapter weight**: start 0.7–0.9 (raise if bikini drifts; lower if face/body gets weird)

## Positive prompt (copy/paste)

photorealistic studio fashion photo, adult Indian female model, age 25+, wearing the exact same navy blue triangle bikini set as the reference image (matching cut, straps, and color), high-end editorial swimwear catalog, clean light gray seamless background, soft diffused studio lighting, natural skin texture, sharp focus, 85mm lens, tasteful pose, non-explicit

## Negative prompt (copy/paste)

child, teen, underage, nude, nipples, areola, explicit, porn, see-through, sheer fabric, lingerie, thong exposed anus, cameltoe, fetish, text, watermark, logo, lowres, blurry, bad anatomy, extra limbs, deformed hands, mutated

## Tips if the bikini still doesn’t match

- Increase **IP-Adapter weight** slightly (e.g. +0.1).
- Add stronger wording: “identical bikini design, identical straps, identical triangle cups, identical bottom cut”.
- If available, use an **inpaint** pass: generate the model first, then mask the bikini area and inpaint with IP-Adapter reference active.

