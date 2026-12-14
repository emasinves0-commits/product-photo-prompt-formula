import os

ENTRY = (
    'Swap only brackets: "Studio photo of [PRODUCT: colour, material, '
    'exact label], centred with crop margin, on [BACKGROUND: seamless '
    'colour + surface], lit by [LIGHTING: softbox left, fill right, rim '
    'behind], shot [ANGLE: eye-level/45°/flat-lay] on [LENS: 85mm, f/8], '
    '[STYLE: clean e-commerce, true colour]; no invented parts, soft '
    'contact shadow. No hands, props, extra text, logos, warped '
    'reflections." Example: "Studio photo of a sage ceramic mug labelled '
    'MORNING, centred with crop margin, on seamless warm-white backdrop, '
    'pale oak surface, lit by softbox left, fill right, rim behind, shot '
    'eye-level on 85mm, f/8, clean e-commerce, true colour; no invented '
    'parts, soft contact shadow. No hands, props, extra text, logos, '
    'warped reflections."'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
