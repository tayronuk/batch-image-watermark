import pytest
from PIL import Image, ImageChops

import main


def run(tmp_path, name, image, *extra):
    source, output = tmp_path / "in", tmp_path / "out"
    source.mkdir()
    image.save(source / name)
    assert main.main([str(source), str(output), "--text", "hello", *extra]) == 0
    return Image.open(output / name)


def test_original_is_untouched_and_result_differs(tmp_path):
    image = Image.new("RGB", (400, 300), "navy")
    result = run(tmp_path, "a.png", image)
    assert ImageChops.difference(Image.open(tmp_path / "in/a.png"), image).getbbox() is None
    assert ImageChops.difference(result.convert("RGB"), image).getbbox() is not None


def test_png_keeps_transparency(tmp_path):
    result = run(tmp_path, "a.png", Image.new("RGBA", (400, 300), (0, 0, 0, 0)))
    assert result.getpixel((0, 0))[3] == 0


@pytest.mark.parametrize("position", main.POSITIONS)
def test_text_stays_inside_and_in_place(position):
    base = Image.new("RGB", (800, 600), "navy")
    done = main.watermark(base, "gyÖ hello", position).convert("RGB")
    left, top, right, bottom = ImageChops.difference(done, base).getbbox()
    assert left > 0 and top > 0 and right < 800 and bottom < 600
    if "left" in position:
        assert right < 500
    if "right" in position:
        assert left > 300
    if "top" in position:
        assert bottom < 200
    if "bottom" in position:
        assert top > 400


def test_broken_file_is_reported(tmp_path):
    (tmp_path / "x.jpg").write_text("not an image")
    assert main.main([str(tmp_path), str(tmp_path / "out"), "--text", "a"]) == 1


def test_same_folder_is_refused(tmp_path):
    with pytest.raises(SystemExit):
        main.main([str(tmp_path), str(tmp_path), "--text", "a"])
