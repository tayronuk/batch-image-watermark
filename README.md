# Batch Image Watermark

[Türkçe](README.tr.md)

[![tests](https://github.com/tayronuk/batch-image-watermark/actions/workflows/tests.yml/badge.svg)](https://github.com/tayronuk/batch-image-watermark/actions/workflows/tests.yml)

Puts a text watermark on every image in a folder. Runs on your own computer, so the photos don't get uploaded anywhere.

![Before and after](docs/before-after.png)

## Usage

You need Python 3.9 or newer.

```bash
git clone https://github.com/tayronuk/batch-image-watermark.git
cd batch-image-watermark
pip install -r requirements.txt
python main.py photos watermarked --text "your name"
```

`photos` is the folder with your images and `watermarked` is where the results go. The originals are not changed.

## Options

| Option | Default | What it does |
|---|---|---|
| `--text` | | The watermark text (required) |
| `--position` | `bottom-right` | `bottom-left`, `top-right`, `top-left` or `center` |
| `--opacity` | `70` | From 1 to 100 |
| `--size` | `6` | Text size as a percentage of the image width |
| `--font` | Arial | Path to a .ttf or .otf file |

It reads jpg, png and webp. Transparent PNGs stay transparent, and phone photos keep the right rotation. Running it again replaces older results with the same name.
