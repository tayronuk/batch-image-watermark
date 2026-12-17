<div align="center">

# ⚡ tayronuk Image Tool
### High-Performance Watermark Automation Utility

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Library-Pillow-green?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Stable-orange?style=for-the-badge)

<p align="center">
  A lightweight, efficient Python script designed to automate the process of adding watermarks to images in bulk. 
  <br>
  Built for content creators who value speed and consistency.
</p>

[Report Bug](https://github.com/tayronuk/tayronuk-Image-Tool/issues) • [Request Feature](https://github.com/tayronuk/tayronuk-Image-Tool/issues)

</div>

---

## 🚀 Overview

**tayronuk Image Tool** eliminates the tedious task of editing photos one by one. Whether you have 10 or 1000 images, this script processes them instantly, adding a professional "tayronuk" watermark and optimizing them for web use.

## ✨ Key Features

* **⚡ Batch Processing:** Process unlimited images in seconds.
* **🎨 Smart Typography:** Dynamically calculates font size based on image resolution (works on 4K & 720p alike).
* **🛡️ Auto-Layering:** Creates a non-destructive transparent layer for watermarks.
* **🔧 Zero Config:** Automatically generates necessary folders (`input`/`output`) if missing.

## 📂 Project Structure

```bash
tayronuk-Image-Tool/
├── input/             # Drop your raw images here
├── output/            # Processed images appear here
├── main.py            # Core automation logic
├── requirements.txt   # Dependencies
└── README.md          # Documentation
```

## 🛠️ Installation & Usage

1.  **Clone the repository and install the dependency**
    ```bash
    git clone https://github.com/tayronuk/tayronuk-Image-Tool.git
    cd tayronuk-Image-Tool
    pip install -r requirements.txt
    ```

2.  **Run the script once** to create the `input/` folder:
    ```bash
    python main.py
    ```

3.  **Put your `.jpg`, `.jpeg` or `.png` images in `input/`** and run it again:
    ```bash
    python main.py
    ```
    Watermarked copies are saved to `output/` as `Tayronuk_<original name>` (JPEG).

## ⚙️ Configuration

Edit the constants at the top of `main.py`:

| Constant | Default | What it does |
|---|---|---|
| `WATERMARK_TEXT` | `"tayronuk"` | Text drawn on every image |
| `INPUT_FOLDER` / `OUTPUT_FOLDER` | `input` / `output` | Source and destination folders |

The script uses `arial.ttf` when it is available and falls back to Pillow's default font.

## 🚧 Roadmap & Improvements

This project is currently in its core version (MVP). Feel free to fork this repository and improve it! Here are some ideas:

* [ ] **GUI Support:** Create a user-friendly interface using `tkinter` or `PyQt`.
* [ ] **Custom Positioning:** Add options to place the watermark in the Center, Top-Left, etc.
* [ ] **Font Selection:** Allow users to choose their own `.ttf` font files.
* [ ] **Format Support:** Add support for `.webp` and `.bmp` files.


<div align="center"> <sub>Built with ❤️ by tayronuk</sub> </div>


