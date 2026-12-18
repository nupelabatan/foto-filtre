import numpy as np
from PIL import Image, ImageFilter, ImageDraw


# Fotoğraf yükleme
def yukle(yol: str) -> np.ndarray:
    return np.array(Image.open(yol).convert("RGB"))


# Fotoğraf kaydetme
def kaydet(d: np.ndarray, yol: str) -> None:
    Image.fromarray(d.astype(np.uint8)).save(yol)


# Gri tonlama
def gri(d: np.ndarray) -> np.ndarray:
    g = (
        0.299 * d[:, :, 0]
        + 0.587 * d[:, :, 1]
        + 0.114 * d[:, :, 2]
    )
    g = g.astype(np.uint8)
    return np.stack([g, g, g], axis=2)


# Parlaklık ayarı
def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    sonuc = d.astype(np.int16) + miktar
    return np.clip(sonuc, 0, 255).astype(np.uint8)


# Negatif efekt
def negatif(d: np.ndarray) -> np.ndarray:
    return (255 - d).astype(np.uint8)


# Eşikleme
def esik(d: np.ndarray, t: int = 128) -> np.ndarray:
    g = gri(d)[:, :, 0]
    bw = np.where(g >= t, 255, 0).astype(np.uint8)
    return np.stack([bw, bw, bw], axis=2)


# Sepya efekti
def sepya(d: np.ndarray) -> np.ndarray:
    r = d[:, :, 0]
    g = d[:, :, 1]
    b = d[:, :, 2]

    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b

    sonuc = np.stack([yr, yg, yb], axis=2)
    return np.clip(sonuc, 0, 255).astype(np.uint8)


# Bulanıklaştırma
def bulanik(d: np.ndarray, yaricap: float = 3) -> np.ndarray:
    im = Image.fromarray(d)
    im = im.filter(ImageFilter.GaussianBlur(yaricap))
    return np.array(im)


# Kenar algılama
def kenar(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d).convert("L")
    im = im.filter(ImageFilter.FIND_EDGES)

    k = np.array(im).astype(np.uint8)
    return np.stack([k, k, k], axis=2)


# 90 derece döndürme
def dondur(d: np.ndarray) -> np.ndarray:
    return np.rot90(d, k=-1).copy()


# Yatay aynalama
def aynala(d: np.ndarray) -> np.ndarray:
    return np.fliplr(d).copy()


# Keskinleştirme
def keskinlestir(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d)
    im = im.filter(ImageFilter.SHARPEN)
    return np.array(im)


# Fotoğrafa yazı ve damga ekleme
def damga(d: np.ndarray, metin: str = "© Foto Filtre") -> np.ndarray:
    im = Image.fromarray(d).convert("RGBA")

    katman = Image.new(
        "RGBA", im.size, (0, 0, 0, 0)
    )

    ciz = ImageDraw.Draw(katman)
    w, h = im.size

    ciz.rectangle(
        [0, max(0, h - 35), w, h],
        fill=(0, 0, 0, 110)
    )

    ciz.text(
        (10, max(0, h - 27)),
        metin,
        fill=(255, 255, 255, 235)
    )

    sonuc = Image.alpha_composite(im, katman)
    return np.array(sonuc.convert("RGB"))


# Dikey aynalama
def dikey_aynala(d: np.ndarray) -> np.ndarray:
    return np.flipud(d).copy()


# Kırmızı ton efekti
def kirmizi_ton(d: np.ndarray) -> np.ndarray:
    sonuc = d.astype(np.int16)
    sonuc[:, :, 0] += 50
    return np.clip(sonuc, 0, 255).astype(np.uint8)


# Soğuk ton efekti
def soguk_ton(d: np.ndarray) -> np.ndarray:
    sonuc = d.astype(np.int16)
    sonuc[:, :, 2] += 50
    return np.clip(sonuc, 0, 255).astype(np.uint8)


# Kontrast artırma
def kontrast(d: np.ndarray) -> np.ndarray:
    sonuc = (d.astype(np.float32) - 128) * 1.5 + 128
    return np.clip(sonuc, 0, 255).astype(np.uint8)


# Kabartma efekti
def kabartma(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d)
    im = im.filter(ImageFilter.EMBOSS)
    return np.array(im)


# Yumuşatma efekti
def yumusat(d: np.ndarray) -> np.ndarray:
    im = Image.fromarray(d)
    im = im.filter(ImageFilter.SMOOTH)
    return np.array(im)
