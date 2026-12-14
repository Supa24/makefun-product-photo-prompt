import os

TEXT = (
    "FORMULA: Studio e-commerce photo of [product, material, color], "
    "centered, filling 75% of a [1:1/4:5] frame, [angle: "
    "45-degree/front/top-down], [seamless background color] over "
    "[surface], [lighting: softbox left, fill right, rim light], "
    "[one scale prop], [lens: 85mm, f/8], [style: clean "
    "premium/minimal], tack-sharp label, true colors, soft grounded "
    "shadow, no hands, duplicates, glare, warped text, or clutter.\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, "
    "centered, filling 75% of a 4:5 frame, 45-degree angle, warm "
    "cream seamless over light oak, softbox left, fill right, gentle "
    "rim light, coffee beans for scale, 85mm, f/8, clean premium "
    "style, tack-sharp logo, true colors, soft grounded shadow, no "
    "hands, duplicates, glare, warped text, or clutter."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
