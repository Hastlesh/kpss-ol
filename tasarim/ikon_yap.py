# -*- coding: utf-8 -*-
"""KPSS Ol simgesi: renkli zemin + beyaz optik form (renkli şıklar) + yeşil tik rozeti (Memur Ol / Ehliyet Ol çizgisi).
Çıktı: tasarim/ikon-1024.png, iOS AppIcon, Android mipmap'leri, Play 512 simgesi."""
import os
from PIL import Image, ImageDraw, ImageFilter

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 4096  # 4 kat büyük çiz, sonra küçült


def renk_gecis(boy, renkler):
    """Sol üstten sağ alta çok renkli geçiş"""
    kucuk = 256
    im = Image.new("RGB", (kucuk, kucuk))
    p = im.load()
    n = len(renkler) - 1
    for y in range(kucuk):
        for x in range(kucuk):
            t = (x + y) / (2 * (kucuk - 1))
            i = min(int(t * n), n - 1)
            f = t * n - i
            a, b = renkler[i], renkler[i + 1]
            p[x, y] = tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))
    return im.resize((boy, boy), Image.BICUBIC)


def ciz():
    im = renk_gecis(S, [(255, 159, 28), (255, 64, 129), (124, 58, 237)]).convert("RGBA")
    d = ImageDraw.Draw(im)
    u = S / 1024

    # Optik form kâğıdı (hafif gölgeli, beyaz)
    x0, y0, x1, y1 = 200 * u, 170 * u, 680 * u, 830 * u
    golge = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(golge).rounded_rectangle((x0 + 18 * u, y0 + 26 * u, x1 + 18 * u, y1 + 26 * u), 44 * u, fill=(40, 0, 80, 90))
    im.alpha_composite(golge.filter(ImageFilter.GaussianBlur(22 * u)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x1, y1), 44 * u, fill=(255, 255, 255, 255))

    # Başlık çizgisi
    d.rounded_rectangle((x0 + 56 * u, y0 + 60 * u, x0 + 330 * u, y0 + 94 * u), 17 * u, fill=(124, 58, 237, 255))

    # 4 satır x 5 şık (A-E), her satırda bir renkli dolu şık
    dolu = [1, 3, 0, 2]
    renkler = [(255, 107, 107), (77, 150, 255), (255, 169, 77), (56, 217, 169)]
    r = 29 * u
    for satir in range(4):
        cy = y0 + 200 * u + satir * 125 * u
        for sik in range(5):
            cx = x0 + 84 * u + sik * 78 * u
            if sik == dolu[satir]:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=renkler[satir] + (255,))
            else:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(205, 205, 222, 255), width=int(7 * u))

    # Tik rozeti (sağ alt, Memur Ol gibi): beyaz halka + yeşil daire + beyaz tik
    cx, cy, R = 705 * u, 715 * u, 165 * u
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 255, 255, 255))
    R2 = 135 * u
    d.ellipse((cx - R2, cy - R2, cx + R2, cy + R2), fill=(27, 178, 108, 255))
    w = int(40 * u)
    tik = [(cx - 70 * u, cy + 2 * u), (cx - 18 * u, cy + 52 * u), (cx + 75 * u, cy - 52 * u)]
    d.line(tik, fill=(255, 255, 255, 255), width=w, joint="curve")
    for px, py in (tik[0], tik[2]):
        d.ellipse((px - w / 2, py - w / 2, px + w / 2, py + w / 2), fill=(255, 255, 255, 255))
    return im


def yaz(im, boy, yol):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    im.resize((boy, boy), Image.LANCZOS).convert("RGB").save(yol, optimize=True)
    print(yol)


if __name__ == "__main__":
    im = ciz()
    yaz(im, 1024, os.path.join(KOK, "tasarim", "ikon-1024.png"))
    yaz(im, 1024, os.path.join(KOK, "iosApp", "Sources", "Assets.xcassets", "AppIcon.appiconset", "ikon-1024.png"))
    yaz(im, 512, os.path.join(KOK, "magaza", "play", "simge_512.png"))
    res = os.path.join(KOK, "composeApp", "src", "androidMain", "res")
    for ad, boy in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        yaz(im, boy, os.path.join(res, "mipmap-" + ad, "ic_launcher.png"))
