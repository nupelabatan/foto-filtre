import numpy as np
from PIL import Image, ImageFilter, ImageDraw


def yukle(yol):
    return np.array(Image.open(yol).convert("RGB"))


def kaydet(d, yol):
    Image.fromarray(d.astype(np.uint8)).save(yol)


def gri(d):
    g = 0.299 * d[:, :, 0] + 0.587 * d[:, :, 1] + 0.114 * d[:, :, 2]
    g = g.astype(np.uint8)
    return np.stack([g, g, g], axis=2)


def parlaklik(d, miktar):
    sonuc = d.astype(np.int16) + miktar
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def negatif(d):
    return (255 - d).astype(np.uint8)


def esik(d, t=128):
    g = gri(d)[:, :, 0]
    bw = np.where(g >= t, 255, 0).astype(np.uint8)
    return np.stack([bw, bw, bw], axis=2)


def sepya(d):
    r = d[:, :, 0]
    g = d[:, :, 1]
    b = d[:, :, 2]
    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b
    sonuc = np.stack([yr, yg, yb], axis=2)
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def bulanik(d, yaricap=3):
    im = Image.fromarray(d)
    return np.array(im.filter(ImageFilter.GaussianBlur(yaricap)))


def kenar(d):
    im = Image.fromarray(d).convert("L")
    im = im.filter(ImageFilter.FIND_EDGES)
    k = np.array(im).astype(np.uint8)
    return np.stack([k, k, k], axis=2)


def dondur(d):
    return np.rot90(d, k=-1).copy()


def aynala(d):
    return np.fliplr(d).copy()


def keskinlestir(d):
    im = Image.fromarray(d)
    return np.array(im.filter(ImageFilter.SHARPEN))


def damga(d, metin="© Foto Filtre"):
    im = Image.fromarray(d).convert("RGBA")
    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ciz = ImageDraw.Draw(katman)
    w, h = im.size
    ciz.rectangle([0, max(0, h - 35), w, h], fill=(0, 0, 0, 110))
    ciz.text((10, max(0, h - 27)), metin, fill=(255, 255, 255, 235))
    sonuc = Image.alpha_composite(im, katman)
    return np.array(sonuc.convert("RGB"))


def dikey_aynala(d):
    return np.flipud(d).copy()


def kirmizi_ton(d):
    sonuc = d.astype(np.int16)
    sonuc[:, :, 0] += 50
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def soguk_ton(d):
    sonuc = d.astype(np.int16)
    sonuc[:, :, 2] += 50
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def kontrast(d):
    sonuc = (d.astype(np.float32) - 128) * 1.5 + 128
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def kabartma(d):
    im = Image.fromarray(d)
    return np.array(im.filter(ImageFilter.EMBOSS))


def yumusat(d):
    im = Image.fromarray(d)
    return np.array(im.filter(ImageFilter.SMOOTH))
