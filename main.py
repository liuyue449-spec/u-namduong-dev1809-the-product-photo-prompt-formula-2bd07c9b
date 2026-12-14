import os

ENTRY = """FORMULA: Photoreal studio e-commerce photo, 1:1: [PRODUCT + color/material], [HERO DETAIL] facing camera, 75% of frame, centered on [warm-white seamless background], [45-degree three-quarter, eye-level] angle, [85mm, f/8] lens, [softbox left, bounce right, soft contact shadow] lighting, [premium catalogue] style; true color, crisp label, no hands, props, text, distortion. Swap only brackets.
EXAMPLE: Photoreal studio e-commerce photo, 1:1: matte sage stoneware mug, speckled glaze and C-handle facing camera, 75% of frame, centered on warm-white seamless background, 45-degree three-quarter, eye-level angle, 85mm, f/8 lens, softbox left, bounce right, soft contact shadow, premium catalogue style; true sage color, crisp rim, no hands, props, text, distortion.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
