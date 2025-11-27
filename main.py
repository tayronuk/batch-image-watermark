import os
from PIL import Image, ImageDraw, ImageFont

INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"
WATERMARK_TEXT = "tayronuk"
OPACITY = 180 

def add_watermark(image_path, output_path, text):
    try:
        with Image.open(image_path).convert("RGBA") as base_image:
            txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
            draw = ImageDraw.Draw(txt_layer)
            
            font_size = int(base_image.width / 15)
            try:
                font = ImageFont.truetype("arial.ttf", font_size)
            except IOError:
                font = ImageFont.load_default()

            text_bbox = draw.textbbox((0, 0), text, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]

            x = base_image.width - text_width - 30
            y = base_image.height - text_height - 30

            draw.text((x, y), text, font=font, fill=(255, 255, 255, OPACITY))

            watermarked = Image.alpha_composite(base_image, txt_layer)
            watermarked.convert("RGB").save(output_path, "JPEG")
            print(f"[OK] {image_path} -> {output_path}")

    except Exception as e:
        print(f"[ERROR] {image_path}: {e}")

def main():
    if not os.path.exists(INPUT_FOLDER):
        os.makedirs(INPUT_FOLDER)
        return
    
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    files = os.listdir(INPUT_FOLDER)
    if not files:
        print("Input folder empty!")
        return

    for filename in files:
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_path = os.path.join(INPUT_FOLDER, filename)
            output_path = os.path.join(OUTPUT_FOLDER, f"Tayronuk_{filename}")
            add_watermark(input_path, output_path, WATERMARK_TEXT)

if __name__ == "__main__":
    main()