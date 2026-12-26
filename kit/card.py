# -*- coding: utf-8 -*-
"""بطاقة تعريفية 1600x900 — بديل محايد عندما لا توجد صورة حرة للاعب.

Usage:
  python3 kit/card.py OUT.jpg "جيرارد مارتن" "Gerard Martin" "1,643" "دقيقة في كل المسابقات هذا الموسم" [--number 24] [--tag "بطاقة تعريفية"]
"""
import sys, os, argparse
from PIL import Image, ImageDraw, ImageFont

AR_BOLD = '/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
AR_REG = '/usr/share/fonts/truetype/noto/NotoSansArabic-Medium.ttf'
LAT_BOLD = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
LAT_REG = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
for p in (LAT_BOLD, LAT_REG):
    if not os.path.exists(p):
        LAT_BOLD = LAT_REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

BLUE = (0, 45, 98)
RED = (150, 20, 60)
DEEP = (10, 18, 38)
WHITE = (255, 255, 255)
SAND = (240, 226, 190)
GREY = (210, 220, 240)

W, H = 1600, 900


def gradient_bg():
    """خلفية بخطوط بلوجرانا مائلة مع تعتيم تدريجي لضمان قراءة النص."""
    im = Image.new('RGB', (W, H), BLUE)
    d = ImageDraw.Draw(im)
    stripe = 170
    x, i = -200, 0
    while x < W + 200:
        col = BLUE if i % 2 == 0 else RED
        d.polygon([(x, 0), (x + stripe, 0), (x + stripe - 260, H), (x - 260, H)], fill=col)
        x += stripe
        i += 1
    shade = Image.new('L', (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for y in range(H):
        sd.line([(0, y), (W, y)], fill=int(150 * (y / H) ** 1.2))
    for x in range(W):
        a = int(90 * (1 - x / W) ** 1.5)
        if a:
            sd.line([(x, 0), (x, H)], fill=a)
    dark = Image.new('RGB', (W, H), DEEP)
    return Image.composite(dark, im, shade)


def piece(text, font, fill, direction=None):
    """يرسم النص في صورة مستقلة ويقصّه إلى حدوده — يتفادى مشاكل محاذاة النص العربي."""
    tmp = Image.new('RGBA', (3000, 700), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    # النص العربي باتجاه rtl يمتد يسارًا من نقطة الرسم، لذا نبدأ من منتصف اللوحة
    d.text((1500, 40), text, font=font, fill=fill, direction=direction)
    bb = tmp.getbbox()
    return tmp.crop(bb) if bb else tmp.crop((0, 0, 1, 1))


def sized(text, path, size, maxw, direction=None, fill=WHITE):
    while size > 12:
        f = ImageFont.truetype(path, size)
        pc = piece(text, f, fill, direction)
        if pc.width <= maxw:
            return pc
        size -= 4
    return piece(text, ImageFont.truetype(path, 12), fill, direction)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('name_ar')
    ap.add_argument('name_lat')
    ap.add_argument('big')
    ap.add_argument('label_ar')
    ap.add_argument('--number', default='')
    ap.add_argument('--tag', default='بطاقة تعريفية')
    ap.add_argument('--club', default='برشلونة')
    a = ap.parse_args()

    im = gradient_bg()
    d = ImageDraw.Draw(im)
    M = 90

    # شارة أعلى اليمين
    tag = sized(a.tag, AR_BOLD, 34, 320, direction='rtl', fill=BLUE)
    pad = 28
    d.rounded_rectangle([W - M - tag.width - 2 * pad, 62, W - M, 62 + tag.height + 2 * pad - 12],
                        radius=33, fill=(255, 255, 255))
    im.paste(tag, (W - M - pad - tag.width, 62 + pad - 6), tag)

    # الرقم الكبير يسارًا
    big = sized(a.big, LAT_BOLD, 330, 720)
    im.paste(big, (M, 200), big)
    lab = sized(a.label_ar, AR_BOLD, 52, 720, direction='rtl', fill=SAND)
    im.paste(lab, (M, 200 + big.height + 40), lab)

    # الاسم بالعربية أسفل اليمين
    nm = sized(a.name_ar, AR_BOLD, 110, 780, direction='rtl')
    y_name = H - M - nm.height - 130
    im.paste(nm, (W - M - nm.width, y_name), nm)

    # الاسم اللاتيني تحته
    lt = sized(a.name_lat.upper(), LAT_REG, 44, 700, fill=(225, 232, 245))
    im.paste(lt, (W - M - lt.width, y_name + nm.height + 18), lt)

    # النادي ورقم القميص
    if a.number:
        club = sized(a.club, AR_REG, 40, 420, direction='rtl', fill=GREY)
        num = sized('#' + a.number, LAT_BOLD, 38, 160, fill=GREY)
        y_club = y_name + nm.height + 18 + lt.height + 22
        im.paste(club, (W - M - club.width, y_club), club)
        im.paste(num, (W - M - club.width - 26 - num.width, y_club + (club.height - num.height)), num)

    # خط فاصل رقيق
    d.line([(M, H - M - 10), (M + 150, H - M - 10)], fill=(255, 255, 255), width=4)

    im.save(a.out, quality=92)
    print('card written', a.out, im.size)


if __name__ == '__main__':
    main()
