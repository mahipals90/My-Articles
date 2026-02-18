## Goal

Generate a **photorealistic image of an adult Indian female model** wearing a bikini that matches the provided reference (navy/ink-blue two-piece: triangle top with thin straps + small front clasp, matching high-cut V/thong bottom).

## Safety / intent constraints

- Subject is **clearly adult (25+), fashion/swimwear**.
- No nudity beyond swimwear coverage. No explicit sexual context or fetish framing.
- Do **not** resemble any real person or celebrity.

## Visual description of the bikini (from reference)

- Color: solid **navy / deep ink blue**
- Top: **triangle cups**, thin shoulder straps, **small front clasp/connector**
- Bottom: matching navy, **high-cut V-shape**, thong/V-string style

## SDXL (Automatic1111 / ComfyUI) — text prompt

### Prompt

adult Indian woman (25+), photorealistic fashion swimwear catalog photo, wearing a solid navy blue triangle bikini top with thin straps and a small front clasp connector, matching high-cut V-thong bikini bottom, clean studio lighting, seamless light gray background, natural skin texture, balanced proportions, sharp focus, 85mm lens look, high detail, professional editorial, neutral confident pose

### Negative prompt

child, teen, underage, naked, nude, nipples, areola, see-through, transparent fabric, lingerie, explicit sexual content, porn, fetish, gangbang, spread legs, cameltoe, pubic hair visible, anatomical errors, extra limbs, distorted hands, bad hands, bad anatomy, deformed, blurry, lowres, watermark, logo, text, overexposed

### Recommended settings

- Model: SDXL base + refiner (optional)
- Size / AR: **832x1216** (2:3) or **1024x1536**
- Steps: 30–40
- CFG: 5–7
- Sampler: DPM++ 2M SDE Karras (or similar)
- Hires fix: 1.5–2.0 upscale, denoise 0.30–0.45

## SDXL — using the bikini image as a reference (recommended)

If your tool supports **image prompt / reference** (e.g., IP-Adapter, “Reference Only”, or image-to-image):

- Use the provided bikini image as a **style/garment reference** (not as an inpaint mask).
- Reference strength: start 0.5–0.8
- Keep prompt focusing on “solid navy triangle bikini with front clasp + matching high-cut V thong bottom”.

## Midjourney v6 — prompt (use the bikini image as the first image)

Upload the bikini reference image, then use:

**Prompt**

adult Indian female fashion model, photorealistic swimwear catalog photo, wearing a solid navy blue triangle bikini with thin straps and small front clasp connector, matching high-cut V-thong bikini bottom, studio lighting, seamless light gray background, editorial, 85mm lens, sharp, natural skin texture --ar 2:3 --style raw --v 6 --iw 1.5

## Notes for better “match to bikini”

- If the generator changes color, add: “**exact solid navy/ink blue**” and reduce stylization.
- If coverage becomes too revealing, add: “**tasteful catalog styling, no explicit posing**” and strengthen the negative prompt.
