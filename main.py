"""Add a text watermark to every image in a folder."""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

TYPES = {".jpg", ".jpeg", ".png", ".webp"}
POSITIONS = ("bottom-right", "bottom-left", "top-right", "top-left", "center")


def load_font(size, path=None):
    if path:
        return ImageFont.truetype(path, size)
    for name in ("arial.ttf", "DejaVuSans.ttf", "Helvetica.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def place(position, image_size, text_size, margin):
    width, height = image_size
    text_width, text_height = text_size
    if position == "center":
        return (width - text_width) // 2, (height - text_height) // 2
    x = margin if "left" in position else width - text_width - margin
    y = margin if "top" in position else height - text_height - margin
    return x, y


def watermark(image, text, position="bottom-right", opacity=70, size=6, font_path=None):
    """size is the text height as a percentage of the image width."""
    base = ImageOps.exif_transpose(image).convert("RGBA")
    font = load_font(max(10, base.width * size // 100), font_path)
    layer = Image.new("RGBA", base.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(layer)
    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    x, y = place(position, base.size, (right - left, bottom - top), base.width // 40)
    alpha = 255 * opacity // 100
    # A thin dark edge keeps the text readable on light photos.
    draw.text((x - left, y - top), text, font=font, fill=(255, 255, 255, alpha),
              stroke_width=max(1, font.size // 30), stroke_fill=(0, 0, 0, alpha // 2))
    return Image.alpha_composite(base, layer)


def process(source, target, text, **options):
    with Image.open(source) as image:
        exif = image.getexif()
        exif.pop(0x0112, None)  # the rotation is already applied
        result = watermark(image, text, **options)
    if source.suffix.lower() in {".jpg", ".jpeg"}:
        result.convert("RGB").save(target, quality=95, exif=exif)
    else:
        result.save(target)


def percent(value):
    number = int(value)
    if not 1 <= number <= 100:
        raise argparse.ArgumentTypeError("use a number from 1 to 100")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="folder with your images")
    parser.add_argument("output", type=Path, help="folder for the results")
    parser.add_argument("--text", required=True, help="the watermark text")
    parser.add_argument("--position", choices=POSITIONS, default="bottom-right")
    parser.add_argument("--opacity", type=percent, default=70, help="1 to 100 (default 70)")
    parser.add_argument("--size", type=percent, default=6,
                        help="text size as a percentage of the image width (default 6)")
    parser.add_argument("--font", help="path to a .ttf or .otf file")
    args = parser.parse_args(argv)

    if not args.input.is_dir():
        parser.error(f"folder not found: {args.input}")
    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must be different folders")

    images = sorted(p for p in args.input.iterdir() if p.suffix.lower() in TYPES)
    args.output.mkdir(parents=True, exist_ok=True)
    failed = 0
    for path in images:
        try:
            process(path, args.output / path.name, args.text, position=args.position,
                    opacity=args.opacity, size=args.size, font_path=args.font)
            print(path.name)
        except OSError as error:
            failed += 1
            print(f"failed {path.name}: {error}", file=sys.stderr)
    print(f"{len(images) - failed} of {len(images)} images done")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
