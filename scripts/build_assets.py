"""用品牌現有素材（Google Drive 下載到 assets-src/）產生網站圖片：
產品圖、組合圖、分區主圖、文章封面、文章內「工具平拍」與「前後對比」。
已經有的檔案不會覆蓋（之後放實拍照就不會被蓋掉）；加 --force 才重產。
用法：python3 scripts/build_assets.py [--force]
"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'assets-src')
OUT = os.path.join(ROOT, 'public', 'images')
FORCE = '--force' in sys.argv
BG = (244, 244, 244)

CODE2SLUG = {'#99': 'glass-oil-film-remover', '#6': 'glass-cleaner', '#A': 'apostle', '#As': 'assassin',
             '#3': 'interior-cleaner', '#H': 'hermit', '#8': 'plastic-restorer', '#1': 'tire-coating',
             '#2': 'wheel-cleaner', '#X': 'xenos', '#4': 'tar-remover', '#5': 'all-purpose-cleaner',
             '#7': 'cleaner-wax', '#O': 'the-one'}
BA = {'#1': 'ba-01.jpg', '#3': 'ba-03.jpg', '#4': 'ba-04.jpg', '#6': 'ba-06.jpg', '#7': 'ba-07.jpg',
      '#8': 'ba-08.jpg', '#A': 'ba-A.jpg', '#H': 'ba-H.jpg', '#X': 'ba-X.jpg'}
# 指定封面（主題吻合的前後對比圖）
COVER = {
    'wheels/tire-browning': 'ba-01.jpg', 'interior/dashboard-streaks': 'ba-03.jpg', 'paint/tar-bugs': 'ba-04.jpg',
    'glass/inside-haze': 'ba-06.jpg', 'paint/white-car-black-streaks': 'ba-07.jpg', 'trim/faded-plastic-restore': 'ba-08.jpg',
    'paint/qd-spray-how-to': 'ba-A.jpg', 'interior/leather-seat-care': 'ba-H.jpg', 'wheels/iron-fallout-color': 'ba-X.jpg',
    'glass/water-repellent-choice': 'apostle-glass-F7.jpg',
}
# 「實際案例前後對比」只放主題吻合的（避免講膠條卻放輪胎圖）
CASE = {
    'wheels/tire-browning': 'ba-01.jpg', 'wheels/tire-shine-oil-vs-water': 'ba-01.jpg', 'wheels/tire-coating-how-often': 'ba-01.jpg',
    'wheels/iron-fallout-color': 'ba-X.jpg', 'wheels/wheel-cleaning-frequency': 'ba-X.jpg', 'wheels/brake-dust': 'ba-X.jpg',
    'paint/tar-bugs': 'ba-04.jpg', 'paint/white-car-black-streaks': 'ba-07.jpg', 'paint/qd-spray-how-to': 'ba-A.jpg',
    'trim/faded-plastic-restore': 'ba-08.jpg', 'trim/whitening-comes-back': 'ba-08.jpg', 'trim/heat-gun': 'ba-08.jpg',
    'interior/leather-seat-care': 'ba-H.jpg', 'interior/sunscreen-stains': 'ba-H.jpg', 'interior/dashboard-streaks': 'ba-03.jpg',
    'glass/inside-haze': 'ba-06.jpg', 'glass/water-repellent-choice': 'apostle-glass-F7.jpg',
}
AREA_IMG = {'glass': 'ba-06.jpg', 'interior': 'ba-H.jpg', 'trim': 'ba-08.jpg', 'wheels': 'ba-X.jpg', 'paint': 'ba-04.jpg'}


MANIFEST = os.path.join(OUT, '.generated.txt')
_prev = set(open(MANIFEST, encoding='utf-8').read().split()) if os.path.exists(MANIFEST) else set()
_made = set()


def save(img, rel):
    path = os.path.join(OUT, rel + '.jpg')
    if os.path.exists(path) and rel not in _prev and not FORCE:
        return False  # 手動放的照片，不動
    _made.add(rel)
    if os.path.exists(path) and not FORCE:
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.convert('RGB').save(path, 'JPEG', quality=82, optimize=True, progressive=True)
    return True


def cutout(code):
    """回傳去背的產品圖（RGBA，已裁到產品範圍）"""
    slug = CODE2SLUG[code]
    if code == '#99':
        im = Image.open(os.path.join(SRC, 'prod-glass-oil-film-remover.png')).convert('RGBA')
        return im.crop((250, 300, 510, 760))  # 罐子（背景與 BG 同色）
    if code == '#As':
        im = Image.open(os.path.join(SRC, 'prod-assassin.jpg')).convert('RGBA')
        im = im.resize((520, 520))
        mask = Image.new('L', im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, *im.size), 40, fill=255)
        im.putalpha(mask)
        return im
    im = Image.open(os.path.join(SRC, f'prod-{slug}.png')).convert('RGBA')
    a = im.getchannel('A')
    bbox = a.point(lambda v: 255 if v > 128 else 0).getbbox()
    im = im.crop(bbox)
    a = im.getchannel('A').point(lambda v: 0 if v < 110 else min(255, int((v - 110) * 255 / 120)))
    im.putalpha(a)
    return im


_cut = {}
def cut(code):
    if code not in _cut:
        _cut[code] = cutout(code)
    return _cut[code]


def shadow(canvas, box):
    x0, y0, x1, y1 = box
    sh = Image.new('L', canvas.size, 0)
    ImageDraw.Draw(sh).ellipse((x0 + (x1 - x0) * 0.1, y1 - 22, x1 - (x1 - x0) * 0.1, y1 + 22), fill=90)
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    dark = Image.new('RGB', canvas.size, (120, 120, 120))
    canvas.paste(dark, (0, 0), sh)


def lineup(codes, size=(1600, 900), height_ratio=0.72):
    W, H = size
    canvas = Image.new('RGB', size, BG)
    items = []
    for c in codes:
        im = cut(c)
        h = int(H * height_ratio * (0.72 if c == '#As' else 1))
        w = int(im.width * h / im.height)
        items.append((c, im.resize((w, h), Image.LANCZOS)))
    gap = 40
    total = sum(i.width for _, i in items) + gap * (len(items) - 1)
    if total > W * 0.9:  # 太寬就縮
        s = W * 0.9 / total
        items = [(c, i.resize((int(i.width * s), int(i.height * s)), Image.LANCZOS)) for c, i in items]
        gap = int(gap * s)
        total = sum(i.width for _, i in items) + gap * (len(items) - 1)
    x = (W - total) // 2
    base = int(H * 0.88)
    for c, im in items:
        y = base - im.height
        shadow(canvas, (x, y, x + im.width, base))
        canvas.paste(im, (x, y), im)
        x += im.width + gap
    return canvas


def crop_wide(name, ybias=0.85):
    im = Image.open(os.path.join(SRC, name)).convert('RGB')
    w, h = im.size
    th = int(w * 9 / 16)
    if th <= h:
        y = int((h - th) * ybias)
        im = im.crop((0, y, w, y + th))
    return im.resize((1600, 900), Image.LANCZOS)


def square_product(code):
    if code == '#99':
        return Image.open(os.path.join(SRC, 'prod-glass-oil-film-remover.png')).convert('RGB')
    if code == '#As':
        return Image.open(os.path.join(SRC, 'prod-assassin.jpg')).convert('RGB')
    canvas = Image.new('RGB', (1200, 1200), BG)
    im = cut(code)
    h = 900
    w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    x, y = (1200 - w) // 2, 1080 - h
    shadow(canvas, (x, y, x + w, 1080))
    canvas.paste(im, (x, y), im)
    return canvas


def fm(path):
    t = open(path, encoding='utf-8').read()
    f = t.split('---', 2)[1]
    g = lambda k: (re.search(rf'^{k}:\s*"?(.*?)"?\s*$', f, re.M) or [None, ''])[1]
    prods = re.findall(r'"(#\w+)"', (re.search(r'^products:.*$', f, re.M) or [''])[0])
    return g('area'), g('slug'), prods, t


n = 0
# 產品
for code, slug in CODE2SLUG.items():
    n += save(square_product(code), f'products/{slug}')
# 組合
kits_src = open(os.path.join(ROOT, 'src/data/kits.ts'), encoding='utf-8').read()
for slug, items in re.findall(r"slug: '([\w-]+)',[\s\S]*?items: \[([^\]]*)\]", kits_src):
    codes = re.findall(r"'(#\w+)'", items)
    if len(codes) == 1:
        codes = codes * 2  # 兩入組
    n += save(lineup(codes), f'kits/{slug}')
# 分區
for key, name in AREA_IMG.items():
    n += save(crop_wide(name), f'areas/{key}')
# 文章
for path in sorted(glob.glob(os.path.join(ROOT, 'src/content/articles/*.md'))):
    area, slug, prods, text = fm(path)
    key = f'{area}/{slug}'
    # 文章封面不放產品圖（要放問題實況照，請實拍後手動放 cover.jpg）
    for no, desc in re.findall(r'data-file="[^"]*/(\d+)"[^>]*>實拍待補【\d+】：(.*?)</div>', text):
        if desc.startswith('本篇工具平拍'):
            n += save(lineup(prods[:4]), f'{key}/{no}')
        elif desc.startswith('實際案例處理前後對比'):
            if key in CASE:
                n += save(crop_wide(CASE[key], 0.35 if 'F7' in CASE[key] else 0.85), f'{key}/{no}')
if FORCE:
    for rel in _prev - _made:
        p = os.path.join(OUT, rel + '.jpg')
        if os.path.exists(p):
            os.remove(p)
            print('removed stale', rel)
open(MANIFEST, 'w', encoding='utf-8').write('\n'.join(sorted(_made | (_prev if not FORCE else set()))))
print('written', n)
