from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


def scale_points(points, scale):
    return [(int(x * scale), int(y * scale)) for x, y in points]


def draw_soft_ellipse(image, bbox, color, blur_radius):
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay, "RGBA")
    draw.ellipse(bbox, fill=color)
    overlay = overlay.filter(ImageFilter.GaussianBlur(blur_radius))
    image.alpha_composite(overlay)


def main():
    scale = 3
    final_size = (768, 1024)
    width, height = final_size[0] * scale, final_size[1] * scale
    cx = width // 2

    canvas = Image.new("RGBA", (width, height), (229, 230, 234, 255))
    draw = ImageDraw.Draw(canvas, "RGBA")

    skin = (181, 127, 90, 255)
    skin_shadow = (130, 88, 60, 90)
    hair = (44, 30, 25, 255)
    bikini = (24, 55, 97, 255)
    bikini_edge = (36, 74, 124, 210)

    left_arm = scale_points(
        [
            (228, 344),
            (180, 420),
            (150, 552),
            (164, 690),
            (198, 774),
            (236, 770),
            (250, 694),
            (244, 560),
            (272, 458),
            (296, 378),
        ],
        scale,
    )
    right_arm = [(width - x, y) for x, y in left_arm]
    draw.polygon(left_arm, fill=skin)
    draw.polygon(right_arm, fill=skin)

    torso = scale_points(
        [
            (286, 304),
            (482, 304),
            (548, 392),
            (560, 560),
            (522, 680),
            (476, 760),
            (452, 868),
            (424, 1006),
            (344, 1006),
            (316, 868),
            (292, 760),
            (246, 680),
            (208, 560),
            (220, 392),
        ],
        scale,
    )
    draw.polygon(torso, fill=skin)

    neck = scale_points([(338, 246), (430, 246), (444, 320), (324, 320)], scale)
    draw.polygon(neck, fill=skin)

    head_box = (
        int((384 - 98) * scale),
        int((176 - 112) * scale),
        int((384 + 98) * scale),
        int((176 + 112) * scale),
    )
    draw.ellipse(head_box, fill=skin)

    hair_back = scale_points(
        [
            (300, 70),
            (468, 70),
            (518, 136),
            (506, 270),
            (472, 338),
            (438, 302),
            (436, 182),
            (418, 130),
            (350, 130),
            (332, 182),
            (330, 302),
            (296, 338),
            (262, 270),
            (250, 136),
        ],
        scale,
    )
    draw.polygon(hair_back, fill=hair)
    hair_top = scale_points(
        [
            (290, 114),
            (478, 114),
            (460, 82),
            (438, 58),
            (394, 42),
            (352, 44),
            (322, 60),
            (300, 90),
        ],
        scale,
    )
    draw.polygon(hair_top, fill=hair)

    eye_y = int(170 * scale)
    eye_half = int(16 * scale)
    draw.arc(
        (
            cx - int(54 * scale),
            eye_y - eye_half,
            cx - int(22 * scale),
            eye_y + eye_half,
        ),
        start=200,
        end=340,
        fill=(60, 42, 34, 180),
        width=int(5 * scale),
    )
    draw.arc(
        (
            cx + int(22 * scale),
            eye_y - eye_half,
            cx + int(54 * scale),
            eye_y + eye_half,
        ),
        start=200,
        end=340,
        fill=(60, 42, 34, 180),
        width=int(5 * scale),
    )
    draw.line(
        [(cx, int(174 * scale)), (cx - int(4 * scale), int(210 * scale))],
        fill=(120, 88, 70, 120),
        width=int(4 * scale),
    )
    draw.arc(
        (
            cx - int(22 * scale),
            int(220 * scale),
            cx + int(22 * scale),
            int(244 * scale),
        ),
        start=10,
        end=170,
        fill=(132, 76, 70, 190),
        width=int(4 * scale),
    )

    left_cup = scale_points(
        [
            (280, 476),
            (346, 444),
            (380, 448),
            (374, 552),
            (342, 626),
            (276, 628),
            (244, 566),
            (248, 514),
        ],
        scale,
    )
    right_cup = [(width - x, y) for x, y in left_cup]
    draw.polygon(left_cup, fill=bikini)
    draw.polygon(right_cup, fill=bikini)

    band = scale_points(
        [
            (286, 602),
            (352, 618),
            (416, 620),
            (482, 602),
            (494, 636),
            (416, 656),
            (352, 654),
            (274, 636),
        ],
        scale,
    )
    draw.polygon(band, fill=bikini)

    strap_width = int(12 * scale)
    draw.line(
        [(int(286 * scale), int(488 * scale)), (int(278 * scale), int(336 * scale))],
        fill=bikini,
        width=strap_width,
    )
    draw.line(
        [(int(262 * scale), int(502 * scale)), (int(250 * scale), int(362 * scale))],
        fill=bikini,
        width=int(9 * scale),
    )
    draw.line(
        [(int((768 - 286) * scale), int(488 * scale)), (int((768 - 278) * scale), int(336 * scale))],
        fill=bikini,
        width=strap_width,
    )
    draw.line(
        [(int((768 - 262) * scale), int(502 * scale)), (int((768 - 250) * scale), int(362 * scale))],
        fill=bikini,
        width=int(9 * scale),
    )

    ring_box = (
        cx - int(14 * scale),
        int(610 * scale),
        cx + int(14 * scale),
        int(638 * scale),
    )
    draw.ellipse(ring_box, fill=(192, 194, 199, 255))
    inner_ring = (
        cx - int(8 * scale),
        int(616 * scale),
        cx + int(8 * scale),
        int(632 * scale),
    )
    draw.ellipse(inner_ring, fill=(229, 230, 234, 255))

    bottom_band = scale_points(
        [
            (220, 742),
            (284, 720),
            (352, 734),
            (416, 734),
            (484, 720),
            (548, 742),
            (532, 810),
            (470, 786),
            (416, 780),
            (352, 780),
            (298, 786),
            (236, 810),
        ],
        scale,
    )
    draw.polygon(bottom_band, fill=bikini)

    bottom_panel = scale_points(
        [
            (296, 786),
            (472, 786),
            (452, 860),
            (430, 954),
            (400, 1022),
            (368, 1022),
            (338, 954),
            (316, 860),
        ],
        scale,
    )
    draw.polygon(bottom_panel, fill=bikini)

    draw.line(
        scale_points([(242, 754), (356, 762), (416, 760), (528, 754)], scale),
        fill=bikini_edge,
        width=int(8 * scale),
        joint="curve",
    )
    draw.line(
        scale_points([(286, 608), (352, 624), (416, 624), (482, 608)], scale),
        fill=bikini_edge,
        width=int(7 * scale),
        joint="curve",
    )

    draw_soft_ellipse(
        canvas,
        (
            int((384 - 150) * scale),
            int((450) * scale),
            int((384 + 150) * scale),
            int((810) * scale),
        ),
        skin_shadow,
        int(40 * scale),
    )
    draw_soft_ellipse(
        canvas,
        (
            int((384 - 72) * scale),
            int((750) * scale),
            int((384 + 72) * scale),
            int((1030) * scale),
        ),
        (20, 42, 78, 46),
        int(26 * scale),
    )

    final = canvas.resize(final_size, Image.Resampling.LANCZOS).convert("RGB")

    output_dir = Path("generated")
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "indian_model_wearing_bikini.png"
    final.save(output_path, format="PNG")
    print(f"Saved {output_path}")


if __name__ == "__main__":
    main()
