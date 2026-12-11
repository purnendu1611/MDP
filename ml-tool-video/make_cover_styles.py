"""Three alternative Reel cover styles (1080x1920): A bold, B clean/light, C neon tech."""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
F = '/usr/share/fonts/opentype/inter/'
M = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def f(w, s): return ImageFont.truetype(F + f'Inter-{w}.otf', s)
def shot(name, y0, w, h):
    fr = Image.open(f'{SRC}/{name}.png').convert('RGB'); ch = int(1080 * h / w)
    return fr.crop((0, y0, 1080, y0 + ch)).resize((w, h), Image.LANCZOS)
def rounded(img, r):
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], r, fill=255)
    o = img.convert('RGBA'); o.putalpha(m); return o
def drop(base, img, pos, blur=24, off=(0, 18), a=150):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(img.split()[-1].point(lambda v: a if v else 0))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (pos[0] + off[0], pos[1] + off[1])); base.alpha_composite(img, pos)
def outlined(d, xy, text, font, fill, stroke=(0, 0, 0), sw=10, anchor='mm'):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)

# ---------- A: bold YouTuber ----------
im = Image.new('RGBA', (1080, 1920), (8, 8, 10, 255)); d = ImageDraw.Draw(im)
rays = Image.new('RGBA', im.size, (0, 0, 0, 0)); rd = ImageDraw.Draw(rays)
for k in range(24):
    a0 = k * 15; c = (40, 40, 48, 255) if k % 2 else (18, 18, 22, 255)
    rd.pieslice([-1400, -600, 2480, 3200], a0, a0 + 15, fill=c)
im.alpha_composite(rays)
hero = rounded(shot('rover', 140, 960, 760), 40)
fr = Image.new('RGBA', (980, 780), (255, 214, 0, 255)); fr = rounded(fr, 48)
drop(im, fr, (50, 760)); im.alpha_composite(hero, (60, 770))
d = ImageDraw.Draw(im)
outlined(d, (540, 250), '6 WEBSITES', f('Black', 150), (255, 214, 0), sw=12)
outlined(d, (540, 420), 'ENGINEERS', f('Black', 150), (255, 255, 255), sw=12)
outlined(d, (540, 575), 'MUST KNOW', f('Black', 120), (255, 255, 255), sw=12)
# badge
bd = Image.new('RGBA', (330, 330), (0, 0, 0, 0)); bdd = ImageDraw.Draw(bd)
pts = [(165 + (165 if i % 2 == 0 else 130) * math.cos(math.radians(i * 15)), 165 + (165 if i % 2 == 0 else 130) * math.sin(math.radians(i * 15))) for i in range(24)]
bdd.polygon(pts, fill=(230, 30, 50)); bdd.text((165, 140), '100%', font=f('Black', 70), fill='white', anchor='mm'); bdd.text((165, 210), 'FREE', font=f('Black', 80), fill='white', anchor='mm')
bd = bd.rotate(-12, resample=Image.BICUBIC, expand=True); im.alpha_composite(bd, (720, 600))
# arrow
ar = Image.new('RGBA', (360, 300), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
ad.line([(30, 40), (250, 220)], fill=(230, 30, 50), width=42); ad.polygon([(300, 270), (170, 250), (280, 140)], fill=(230, 30, 50))
im.alpha_composite(ar, (40, 640))
d = ImageDraw.Draw(im)
d.rounded_rectangle([70, 1620, 1010, 1790], 30, fill=(255, 214, 0))
d.text((540, 1675), 'SYSTEM DESIGN • DSA • ARDUINO', font=f('Black', 46), fill=(8, 8, 10), anchor='mm')
d.text((540, 1740), 'ROBOTICS • NETWORKING • ELECTRONICS', font=f('Black', 40), fill=(8, 8, 10), anchor='mm')
im.convert('RGB').save(f'{OUT}/cover-A-bold.jpg', quality=94)

# ---------- B: clean & light ----------
im = Image.new('RGBA', (1080, 1920), (245, 239, 226, 255)); d = ImageDraw.Draw(im)
for x in range(0, 1080, 48):
    for y in range(0, 1920, 48): d.point((x, y), fill=(214, 205, 186))
d.text((80, 230), 'Bookmark', font=f('Black', 140), fill=(24, 24, 27))
d.text((80, 390), 'these', font=f('Black', 140), fill=(24, 24, 27))
d.rounded_rectangle([520, 400, 750, 560], 28, fill=(255, 77, 109)); d.text((635, 478), '6', font=f('Black', 150), fill='white', anchor='mm')
d.text((80, 560), 'websites.', font=f('Black', 140), fill=(24, 24, 27))
d.text((84, 745), 'Free, interactive lessons for engineers', font=f('SemiBold', 44), fill=(90, 84, 72))
cards = [('dts', 560, (124, 156, 255), -8, (70, 900)), ('ard', 250, (46, 196, 182), 6, (430, 960)),
         ('algo', 200, (255, 77, 109), -4, (110, 1290)), ('rover', 160, (255, 122, 89), 7, (470, 1330))]
for k, y0, col, ang, pos in cards:
    c = Image.new('RGBA', (520, 360), col + (255,)); c = rounded(c, 30)
    c.alpha_composite(rounded(shot(k, y0, 496, 336), 22), (12, 12))
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True); drop(im, c, pos, blur=20, off=(0, 16), a=90)
d = ImageDraw.Draw(im)
d.rounded_rectangle([80, 1760, 1000, 1850], 45, fill=(24, 24, 27))
d.text((540, 1805), 'Save this for later  →', font=f('Black', 46), fill=(245, 239, 226), anchor='mm')
im.convert('RGB').save(f'{OUT}/cover-B-clean.jpg', quality=94)

# ---------- C: neon tech ----------
G = (57, 255, 140)
im = Image.new('RGBA', (1080, 1920), (4, 10, 8, 255)); d = ImageDraw.Draw(im)
for y in range(0, 1920, 60): d.line([(0, y), (1080, y)], fill=(12, 34, 24), width=2)
for x in range(0, 1080, 60): d.line([(x, 0), (x, 1920)], fill=(12, 34, 24), width=2)
glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
gd.text((540, 260), '> 6_SITES', font=ImageFont.truetype(M, 150), fill=G + (255,), anchor='mm')
gd.text((540, 430), 'ENGINEERS', font=ImageFont.truetype(M, 120), fill=(255, 255, 255, 255), anchor='mm')
gd.text((540, 570), 'MUST_KNOW()', font=ImageFont.truetype(M, 110), fill=G + (255,), anchor='mm')
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18))); im.alpha_composite(glow)
d = ImageDraw.Draw(im)
# phone
px, py, pw, ph = 250, 700, 580, 1040
ph_img = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); pd = ImageDraw.Draw(ph_img)
pd.rounded_rectangle([0, 0, pw - 1, ph - 1], 70, fill=(20, 24, 22), outline=G, width=6)
scr = Image.open(f'{SRC}/proto.png').convert('RGB').resize((pw - 44, int((pw - 44) * 1920 / 1080)))
scr = scr.crop((0, 0, pw - 44, ph - 44)); ph_img.alpha_composite(rounded(scr, 50), (22, 22))
pd.rounded_rectangle([pw / 2 - 70, 30, pw / 2 + 70, 58], 14, fill=(20, 24, 22))
gl = Image.new('RGBA', (pw + 120, ph + 120), (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle([60, 60, pw + 60, ph + 60], 70, outline=G + (255,), width=20)
im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)), (px - 60, py - 60)); im.alpha_composite(ph_img, (px, py))
tags = [('SYS_DESIGN', 60, 820), ('NETWORKING', 850, 900), ('ARDUINO', 60, 1150), ('ROBOTICS', 860, 1250), ('DSA', 90, 1480), ('CIRCUITS', 850, 1560)]
d = ImageDraw.Draw(im)
for t, x, y in tags:
    fo = ImageFont.truetype(M, 34); bb = d.textbbox((0, 0), t, font=fo); w = bb[2] - bb[0] + 36
    x = min(x, 1080 - w - 30)
    d.rounded_rectangle([x, y, x + w, y + 60], 12, fill=(4, 10, 8), outline=G, width=3); d.text((x + w / 2, y + 30), t, font=fo, fill=G, anchor='mm')
d.text((540, 1815), '[ FREE • INTERACTIVE • 3D ]', font=ImageFont.truetype(M, 48), fill=(255, 255, 255), anchor='mm')
im.convert('RGB').save(f'{OUT}/cover-C-neon.jpg', quality=94)
print('ok')
