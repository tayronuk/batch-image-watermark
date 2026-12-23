# Toplu Filigran Ekleme

[English](README.md)

Bir klasördeki bütün görsellere yazı filigranı ekler. Kendi bilgisayarında çalışır, fotoğraflar hiçbir yere yüklenmez.

![Öncesi ve sonrası](docs/before-after.png)

## Kullanım

Python 3.9 ya da üstü gerekir.

```bash
git clone https://github.com/tayronuk/batch-image-watermark.git
cd batch-image-watermark
pip install -r requirements.txt
python main.py photos watermarked --text "adın"
```

`photos` görsellerin olduğu klasör, `watermarked` sonuçların yazılacağı yerdir. Asıl dosyalar değişmez.

## Seçenekler

| Seçenek | Varsayılan | Ne yapar |
|---|---|---|
| `--text` | | Filigran yazısı (zorunlu) |
| `--position` | `bottom-right` | `bottom-left`, `top-right`, `top-left` ya da `center` |
| `--opacity` | `70` | 1 ile 100 arası |
| `--size` | `6` | Yazı boyutu, görsel genişliğinin yüzdesi |
| `--font` | Arial | .ttf ya da .otf dosyasının yolu |

jpg, png ve webp okur. Saydam PNG'ler saydam kalır, telefon fotoğraflarının yönü bozulmaz. Yeniden çalıştırınca aynı adlı eski sonuçların üzerine yazar.
