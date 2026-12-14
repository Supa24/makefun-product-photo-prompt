import os

TEXT = (
    "FORMULA: Studio product photo of [product + material/color], "
    "[hero angle: 45 degrees/top-down/front], on [seamless background "
    "color], [lighting: softbox left + rim light], [surface + one scale "
    "prop], [lens: 85mm, f/8], ultra-sharp label text, true colors, "
    "soft natural shadow grounding the product, no hands, no clutter, "
    "e-commerce hero shot.\n"
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, "
    "45-degree hero angle, on a warm cream seamless background, "
    "softbox left + gentle rim light, on light oak with coffee beans "
    "for scale, 85mm f/8, ultra-sharp logo, true colors, soft natural "
    "shadow grounding the mug, no hands, no clutter, e-commerce hero shot."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
