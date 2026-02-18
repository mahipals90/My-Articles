#!/usr/bin/env python3

import argparse
import os
import sys


MIDJOURNEY_PROMPT = (
    "PASTE_BIKINI_IMAGE_URL_HERE photorealistic studio fashion photo of an adult "
    "Indian female model (age 25+), standing, wearing the exact same navy blue triangle "
    "bikini set from the reference image (matching cut, straps, and color), clean light "
    "gray seamless background, soft diffused studio lighting, natural skin texture, "
    "85mm lens look, high-end editorial swimwear catalog, tasteful pose, non-explicit, "
    "no nudity, no see-through fabric, no text, no watermark --ar 2:3 --style raw --s 100 --v 6"
)

SDXL_POSITIVE = (
    "photorealistic studio fashion photo, adult Indian female model, age 25+, "
    "wearing the exact same navy blue triangle bikini set as the reference image "
    "(matching cut, straps, and color), high-end editorial swimwear catalog, clean "
    "light gray seamless background, soft diffused studio lighting, natural skin texture, "
    "sharp focus, 85mm lens, tasteful pose, non-explicit"
)

SDXL_NEGATIVE = (
    "child, teen, underage, nude, nipples, areola, explicit, porn, see-through, sheer fabric, "
    "lingerie, thong exposed anus, cameltoe, fetish, text, watermark, logo, lowres, blurry, "
    "bad anatomy, extra limbs, deformed hands, mutated"
)


def _file_exists(path: str) -> bool:
    try:
        return os.path.isfile(path)
    except OSError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print ready-to-copy prompts to generate an adult Indian model wearing your bikini reference."
    )
    parser.add_argument(
        "--bikini",
        required=True,
        help="Path to the bikini reference image you saved locally (e.g. bikini.jpg).",
    )
    args = parser.parse_args()

    if not _file_exists(args.bikini):
        print(f"ERROR: bikini image not found at: {args.bikini}", file=sys.stderr)
        return 2

    print("Midjourney prompt (replace the placeholder URL with your uploaded bikini image URL):\n")
    print(MIDJOURNEY_PROMPT)
    print("\n" + "-" * 80 + "\n")

    print("SDXL positive prompt:\n")
    print(SDXL_POSITIVE)
    print("\nSDXL negative prompt:\n")
    print(SDXL_NEGATIVE)
    print("\nNotes:")
    print("- Keep 'age 25+' to avoid accidental underage depictions.")
    print("- Keep it non-explicit; avoid nudity/see-through wording.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

