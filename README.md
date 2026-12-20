# Tayronuk Image Tool

A Python script that adds a text watermark to every image in a folder. The text goes in the bottom right corner and its size depends on the width of the image.

## Usage

```bash
git clone https://github.com/tayronuk/tayronuk-Image-Tool.git
cd tayronuk-Image-Tool
pip install -r requirements.txt
python main.py
```

The first run creates an `input` folder. Put your jpg or png images in it and run the script again. The results are saved to `output` as `Tayronuk_<original name>`. The originals don't change.

## Settings

These are at the top of `main.py`:

| Name | Default | What it is |
|---|---|---|
| `WATERMARK_TEXT` | `tayronuk` | The text on the image |
| `OPACITY` | `180` | 0 is invisible, 255 is solid |
| `INPUT_FOLDER`, `OUTPUT_FOLDER` | `input`, `output` | Folders to use |

The output is always JPEG data, so transparent parts of a PNG are lost.
