#!/usr/bin/env python3
"""
Generate a photorealistic image of an Indian model wearing a navy bikini.

Dependencies:
  - diffusers
  - torch
  - Pillow
"""

from __future__ import annotations

import argparse
from pathlib import Path

import torch
from diffusers import StableDiffusionPipeline
from PIL import Image


PROMPT = (
    "realistic studio photo of an adult Indian woman model with natural body proportions, "
    "standing front view, wearing a plain dark navy two-piece bikini, triangle top with thin "
    "straps and a small center connector, matching plain bikini bottom, neutral light gray "
    "background, full body"
)

NEGATIVE_PROMPT = (
    "nsfw, explicit nude, topless, monokini, one-piece swimsuit, skirt, cover-up, belt, extra "
    "waistband, deformed body, elongated torso, extra limbs, cartoon, watermark"
)


def _postprocess_proportions(image: Image.Image) -> Image.Image:
    """
    Slightly compress the torso region to avoid occasional SD-turbo stretching artifacts.
    """
    image = image.convert("RGB")
    width, height = image.size
    y1, y2 = 220, 560
    shrink = 0.68

    top = image.crop((0, 0, width, y1))
    middle = image.crop((0, y1, width, y2))
    bottom = image.crop((0, y2, width, height))

    middle = middle.resize((width, int((y2 - y1) * shrink)), Image.Resampling.LANCZOS)
    merged = Image.new("RGB", (width, top.height + middle.height + bottom.height))
    merged.paste(top, (0, 0))
    merged.paste(middle, (0, top.height))
    merged.paste(bottom, (0, top.height + middle.height))
    return merged.resize((width, height), Image.Resampling.LANCZOS)


def generate_image(output_path: Path, seed: int) -> None:
    pipe = StableDiffusionPipeline.from_pretrained(
        "stabilityai/sd-turbo",
        torch_dtype=torch.float32,
        variant="fp16",
    )
    pipe = pipe.to("cpu")
    pipe.safety_checker = None

    generator = torch.Generator(device="cpu").manual_seed(seed)
    image = pipe(
        prompt=PROMPT,
        negative_prompt=NEGATIVE_PROMPT,
        num_inference_steps=4,
        guidance_scale=2.0,
        height=768,
        width=512,
        generator=generator,
    ).images[0]

    final_image = _postprocess_proportions(image)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    final_image.save(output_path, format="PNG")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create an Indian model bikini image.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("indian_model_wearing_bikini_final.png"),
        help="Output PNG file path",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=505,
        help="Random seed for deterministic output",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    generate_image(args.output, args.seed)
    print(f"Saved image to: {args.output}")


if __name__ == "__main__":
    main()
