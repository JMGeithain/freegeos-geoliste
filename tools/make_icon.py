#!/usr/bin/env python3
"""Symbole von GeoListe in den 16 GEOS-Farben: Programm (Klemmbrett mit
Liste und Stift) und Dokument (Blatt mit Eselsohr). Erzeugt
GeoListe/glicon.goh, icon/geoliste-64x40.pcx und
icon/geoliste-dokument-64x40.pcx zum Nachbearbeiten im Icon-Editor sowie
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py"""
import os
from PIL import Image, ImageDraw

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = 16                                      # durchsichtig
BLACK, BLUE, GREEN, CYAN, RED, BROWN, LGRAY, DGRAY = 0, 1, 2, 3, 4, 6, 7, 8
LBLUE, LGREEN, LCYAN, LRED, PINK, YELLOW, WHITE = 9, 10, 11, 12, 13, 14, 15

def lines(d, x, y, w, n, step, q, on):
    """n Listenzeilen: Kaestchen der Groesse q mit Haken, dahinter Schrift"""
    for i in range(n):
        yy = y + i * step
        d.rectangle([x, yy, x + q, yy + q], fill=WHITE, outline=BLACK if q > 3 else DGRAY)
        if i < on:
            if q > 4:
                for k in (0, 1):
                    d.line([(x + 1, yy + q // 2 + k), (x + q // 2, yy + q - 1 + k - 1),
                            (x + q + 1, yy - 1 + k)], fill=GREEN)
            else:
                d.rectangle([x + 1, yy + 1, x + q - 1, yy + q - 1], fill=GREEN)
        ln = w - q - 4 - (i % 2) * (w // 5)
        d.line([(x + q + 3, yy + q // 2), (x + q + 3 + ln, yy + q // 2)],
               fill=LGRAY if i < on else BLUE, width=2 if q > 4 else 1)


def pencil(d, x, y, n):
    """Stift schraeg, Spitze in x/y, n = Laenge"""
    d.polygon([(x, y), (x + 1, y - 5), (x + n, y - n - 4), (x + n + 4, y - n),
               (x + 5, y - 1)], fill=YELLOW, outline=BLACK)
    d.polygon([(x, y), (x + 1, y - 5), (x + 5, y - 1)], fill=WHITE, outline=BLACK)
    d.polygon([(x + n - 2, y - n - 2), (x + n, y - n - 4), (x + n + 4, y - n),
               (x + n + 2, y - n + 2)], fill=LRED, outline=BLACK)
    d.point([(x, y), (x + 1, y - 1)], fill=BLACK)


def app(W, H):
    """Klemmbrett mit Liste und Stift"""
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    if W == 64:
        d.rectangle([12, 3, 46, 39], fill=BROWN, outline=BLACK)
        d.rectangle([15, 7, 43, 36], fill=WHITE, outline=DGRAY)
        d.rectangle([22, 1, 36, 7], fill=LGRAY, outline=BLACK)
        d.line([(24, 3), (34, 3)], fill=WHITE)
        lines(d, 18, 10, 22, 4, 6, 5, 2)
        pencil(d, 37, 36, 15)
    elif W == 48:
        d.rectangle([8, 2, 34, 29], fill=BROWN, outline=BLACK)
        d.rectangle([10, 5, 32, 27], fill=WHITE, outline=DGRAY)
        d.rectangle([16, 0, 26, 5], fill=LGRAY, outline=BLACK)
        lines(d, 12, 8, 18, 4, 5, 3, 2)
        pencil(d, 27, 27, 11)
    elif W == 32:
        d.rectangle([5, 1, 25, 19], fill=BROWN, outline=BLACK)
        d.rectangle([7, 3, 23, 17], fill=WHITE)
        d.rectangle([12, 0, 18, 3], fill=LGRAY, outline=BLACK)
        lines(d, 8, 5, 14, 3, 4, 2, 2)
    else:                                   # 15x15 fuer Werkzeugleisten
        d.rectangle([1, 1, 13, 14], fill=BROWN, outline=BLACK)
        d.rectangle([3, 3, 11, 12], fill=WHITE)
        d.rectangle([5, 0, 9, 2], fill=LGRAY, outline=BLACK)
        for y in (5, 8, 11):
            d.point([(4, y)], fill=GREEN)
            d.line([(6, y), (10, y)], fill=BLUE)
    return im


def doc(W, H):
    """Blatt mit Eselsohr und kleiner Liste"""
    im = Image.new('P', (W, H), T)
    d = ImageDraw.Draw(im)
    if W == 15:
        d.polygon([(1, 0), (9, 0), (13, 4), (13, 14), (1, 14)], fill=WHITE, outline=BLACK)
        for y in (6, 9, 12):
            d.point([(3, y)], fill=GREEN)
            d.line([(5, y), (11, y)], fill=BLUE)
        return im
    k = {64: (15, 0, 34, 39, 9), 48: (12, 0, 26, 29, 7), 32: (8, 0, 17, 19, 5)}[W]
    x, y, w, h, e = k
    d.polygon([(x, y), (x + w - e, y), (x + w, y + e), (x + w, y + h), (x, y + h)],
              fill=WHITE, outline=BLACK)
    d.polygon([(x + w - e, y), (x + w - e, y + e), (x + w, y + e)], fill=LGRAY, outline=BLACK)
    if W == 64:
        lines(d, x + 4, y + 11, 24, 4, 7, 5, 2)
    elif W == 48:
        lines(d, x + 3, y + 9, 19, 4, 5, 3, 2)
    else:
        lines(d, x + 2, y + 7, 13, 3, 4, 2, 2)
    return im


def data(im):
    """je Zeile: Maske (1 Bit), dann Farben (4 Bit)"""
    W, H = im.size
    out = []
    for y in range(H):
        row = [im.getpixel((x, y)) for x in range(W)]
        for x in range(0, W, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < W and row[x + k] != T))
        row = [0 if v == T else v for v in row] + [0]
        out += [(row[x] << 4) | row[x + 1] for x in range(0, W, 2)]
    return out


KINDS = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
SIZES = [('L%sIconMoniker' % n, a, b, app(w, h)) for n, a, b, w, h in KINDS] + \
        [('LDoc%sIconMoniker' % n, a, b, doc(w, h)) for n, a, b, w, h in KINDS]
txt = '/* Erzeugt von tools/make_icon.py - Symbole von Programm und Dokument */\n\n'
for name, size, style, im in SIZES:
    dat, (W, H) = data(im), im.size
    txt += ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            % (name, size, style, W, H, len(dat) + 6, W, H))
    txt += ',\n'.join('\t' + ', '.join('0x%02x' % v for v in dat[i:i + 16]) for i in range(0, len(dat), 16))
    txt += ',\n\tGSEndString()\n    }\n}\n\n'
open(os.path.join(here, '..', 'GeoListe', 'glicon.goh'), 'w').write(txt)


def rgb(im, bg, z):
    o = Image.new('RGB', im.size, bg)
    for y in range(im.height):
        for x in range(im.width):
            if im.getpixel((x, y)) != T:
                o.putpixel((x, y), GEOS[im.getpixel((x, y))])
    return o.resize((im.width * z, im.height * z), Image.NEAREST)


for im, name in ((SIZES[0][3], 'geoliste'), (SIZES[4][3], 'geoliste-dokument')):
    pcx = Image.new('P', im.size)
    pcx.putpalette(sum(map(list, GEOS), []) + [0] * 720)
    pcx.putdata([15 if v == T else v for v in im.getdata()])
    pcx.save(os.path.join(here, '..', 'icon', name + '-64x40.pcx'))
prev = Image.new('RGB', (690, 350), (170, 170, 170))
for r in range(2):
    x = 10
    for _, _, _, im in SIZES[r * 4:r * 4 + 4]:
        prev.paste(rgb(im, (170, 170, 170), 4), (x, 10 + r * 170))
        x += im.width * 4 + 15
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))
