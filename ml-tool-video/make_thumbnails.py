"""Build Instagram/Shorts cover (1080x1920) and YouTube thumbnail (1280x720)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = sys.argv[1]; OUT = sys.argv[2]
F = '/usr/share/fonts/opentype/inter/'
def font(w, s): return ImageFont.truetype(F + f'Inter-{w}.otf', s)
BG = (11, 16, 32)
SITES = [('dts', 'System Design', (124, 156, 255), 560), ('proto', 'Networking', (63, 210, 224), 300),
         ('elec', 'Electronics', (255, 181, 71), 170), ('ard', 'Arduino', (46, 196, 182), 250),
         ('rover', 'RoverKit', (255, 122, 89), 160), ('algo', 'Algorithms', (255, 77, 109), 200)]

def bg(w, h):
    im = Image.new('RGB', (w, h), BG)
    glow = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(glow)
    d.ellipse([w * .1, -h * .15, w * .9, h * .35], fill=(40, 58, 140))
    d.ellipse([-w * .3, h * .7, w * .5, h * 1.2], fill=(60, 30, 100))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(160)), 0.8)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 36):
        for y in range(0, h, 36): d.point((x, y), fill=(32, 42, 84))
    return im

def grad_text(im, xy, text, fnt, cols, anchor='mm'):
    d = ImageDraw.Draw(im); box = d.textbbox(xy, text, font=fnt, anchor=anchor)
    w, h = box[2] - box[0], box[3] - box[1]
    g = Image.new('RGB', (w, h)); gd = ImageDraw.Draw(g)
    for x in range(w):
        t = x / max(1, w - 1); seg = min(len(cols) - 2, int(t * (len(cols) - 1))); u = t * (len(cols) - 1) - seg
        c = tuple(int(cols[seg][k] * (1 - u) + cols[seg + 1][k] * u) for k in range(3)); gd.line([(x, 0), (x, h)], fill=c)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text(xy, text, font=fnt, fill=255, anchor=anchor)
    im.paste(g, (box[0], box[1]), m.crop(box))

def tile(name, col, y0, tw, th, n):
    fr = Image.open(f'{SRC}/{name}.png').convert('RGB')
    ch = int(1080 * th / tw); c = fr.crop((0, y0, 1080, y0 + ch)).resize((tw, th), Image.LANCZOS)
    r = 22; mask = Image.new('L', (tw, th), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw - 1, th - 1], r, fill=255)
    out = Image.new('RGBA', (tw + 16, th + 16), (0, 0, 0, 0)); od = ImageDraw.Draw(out)
    od.rounded_rectangle([0, 0, tw + 15, th + 15], r + 8, fill=col + (255,))
    out.paste(c, (8, 8), mask)
    bs = int(th * 0.3); od.rounded_rectangle([18, 18, 18 + bs, 18 + bs], bs // 4, fill=col + (255,))
    od.text((18 + bs / 2, 18 + bs / 2), str(n), font=font('Black', int(bs * .72)), fill=BG, anchor='mm')
    return out

def shadow(im, tl, pos):
    sh = Image.new('RGBA', tl.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([0, 0, tl.size[0] - 1, tl.size[1] - 1], 30, fill=(0, 0, 0, 170))
    im.paste(sh.filter(ImageFilter.GaussianBlur(14)), (pos[0] + 8, pos[1] + 14), sh.filter(ImageFilter.GaussianBlur(14)))
    im.paste(tl, pos, tl)

# ---- vertical cover 1080x1920 ----
im = bg(1080, 1920).convert('RGBA'); d = ImageDraw.Draw(im)
grad_text(im, (540, 420), '6 WEBSITES', font('Black', 150), [(63, 210, 224), (124, 156, 255), (255, 77, 109)])
d.text((540, 585), 'every engineer', font=font('ExtraBold', 96), fill=(232, 236, 255), anchor='mm')
d.text((540, 690), 'MUST KNOW', font=font('Black', 110), fill=(255, 181, 71), anchor='mm')
tw, th = 470, 290
for i, (k, nm, col, y0) in enumerate(SITES):
    cx = 60 + (i % 2) * (tw + 40); cy = 800 + (i // 2) * (th + 52)
    shadow(im, tile(k, col, y0, tw, th, i + 1), (cx, cy))
d.rounded_rectangle([190, 1770, 890, 1858], 44, fill=(255, 77, 109))
d.text((540, 1814), 'FREE  •  INTERACTIVE  •  3D', font=font('Black', 44), fill='white', anchor='mm')
im.convert('RGB').save(f'{OUT}/cover-instagram-shorts-1080x1920.jpg', quality=94)

# ---- YouTube 1280x720 ----
im = bg(1280, 720).convert('RGBA'); d = ImageDraw.Draw(im)
grad_text(im, (270, 250), '6', font('Black', 300), [(63, 210, 224), (124, 156, 255), (255, 77, 109)])
d.text((270, 420), 'WEBSITES', font=font('Black', 82), fill='white', anchor='mm')
d.text((270, 500), 'every engineer', font=font('ExtraBold', 46), fill=(232, 236, 255), anchor='mm')
d.text((270, 560), 'MUST KNOW', font=font('Black', 62), fill=(255, 181, 71), anchor='mm')
tw, th = 330, 204
for i, (k, nm, col, y0) in enumerate(SITES):
    cx = 545 + (i % 2) * (tw + 36); cy = 22 + (i // 2) * (th + 30)
    shadow(im, tile(k, col, y0, tw, th, i + 1), (cx, cy))
im.convert('RGB').save(f'{OUT}/thumbnail-youtube-1280x720.jpg', quality=94)
print('ok')
