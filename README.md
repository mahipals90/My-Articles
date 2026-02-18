# Indian model wearing this bikini (prompt pack)

This repo contains **ready-to-copy prompts** and a simple workflow to generate a **photorealistic image of an adult Indian fashion model** wearing the **same bikini as your reference image**.

## Important constraints (please keep)

- **Adult only**: explicitly specify the model is **25+**.
- **Non-explicit**: bikini fashion photo, no nudity, no explicit sexual content.
- **No real person**: do not name or reference any real individual.

## What you need

- The bikini reference image you uploaded in chat (save it locally, e.g. `bikini.jpg`).
- A generator that supports **image reference + text prompt**, such as:
  - **Midjourney** (image URL prompt)
  - **Stable Diffusion XL** via **ComfyUI** (IP-Adapter + optional ControlNet)

## Prompts

See:
- `prompts/midjourney.md`
- `prompts/sdxl-comfyui.md`

## Optional helper

Run the helper to print the prompt text and reminders:

```bash
python scripts/prompt_helper.py --bikini "bikini.jpg"
```
