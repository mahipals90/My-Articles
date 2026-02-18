# Image prompts: fictional adult Indian model wearing the provided bikini

Use these with your preferred generator. The key to “this bikini” is **feeding the bikini image as a reference** (image prompt / IP-Adapter / reference-only) and **explicitly describing** it (navy triangle top, thin straps, matching thong bottom).

## Midjourney (v6) — easiest “image reference”

1. Upload your bikini image to Midjourney.
2. Copy its image URL and paste it at the start of the prompt.

**Prompt (photoreal fashion editorial):**

```
[PASTE_BIKINI_IMAGE_URL] photorealistic fashion editorial photo of a fictional adult Indian female model (25 years old), full body, wearing the exact same navy blue triangle bikini with thin shoulder straps and matching navy thong bikini bottom from the reference image, natural skin texture, realistic fabric, studio lighting, neutral background, 85mm lens, high detail --ar 2:3 --style raw --s 100 --no nude --no nipples --no see-through --no lingerie
```

**If the bikini doesn’t match closely enough:**
- Increase image weight: add `--iw 1.5` (try 1.0–2.0).
- Add: “exact color match, exact strap shape, exact cut”.

## SDXL (Automatic1111 / Fooocus / Invoke / etc.) — text-only fallback (no reference)

If you can’t use an image reference feature, this gets you *very close* by description.

**Positive prompt:**

```
photorealistic fashion shoot, fictional adult Indian woman (25 years old), full body, standing, wearing a navy blue triangle bikini top with thin straps and a small center clasp, matching navy thong bikini bottom, realistic fabric texture, clean neutral background, softbox lighting, 85mm lens, high detail, sharp focus
```

**Negative prompt:**

```
nude, nipples, areola, see-through, lingerie, underwear, topless, explicit, child, teen, lowres, blurry, deformed, bad anatomy, extra limbs, watermark, text, logo
```

**Suggested settings (SDXL):**
- Size: `832x1216` (or `1024x1536` if your GPU can handle it)
- Steps: `25–35`
- CFG: `4.5–6.5`
- Sampler: `DPM++ 2M Karras`

## ComfyUI — best “use this exact bikini” control (IP-Adapter)

High-level workflow:
- SDXL base checkpoint
- **IP-Adapter (style/reference)** using your bikini image
- Optional: OpenPose control for consistent pose

**Prompt:**

```
photorealistic fashion editorial, fictional adult Indian female model (25 years old), full body, wearing the exact same navy triangle bikini and matching navy thong bottom as the reference image, realistic fabric, accurate strap shape and cut, neutral background, studio lighting, high detail
```

**Negative prompt:**

```
nude, nipples, see-through, lingerie, explicit, child, teen, watermark, text, logo, deformed
```

Tips:
- If IP-Adapter over-stylizes the whole image, lower IP-Adapter weight or switch to a “reference-only” node/mode if available.
- If the bikini color shifts, add “exact navy color, color-accurate” and reduce creative stylization.

