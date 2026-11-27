"""在每篇文章內文自動加圖片位置（實拍待補框），並統一編號。

規則：
- 每個 H2 段落加一張（頻率表、清單、專業、新手提醒這類不加；段落已有圖、或底下有步驟 H3 的不加）
- 每個「步驟／第 N 步」H3 加一張操作圖
- 手寫的實拍待補框保留，一起重新編號
- 每個框帶 data-file="<分區>/<slug>/<編號>"、data-alt="圖片說明"
  照片放到 public/images/<分區>/<slug>/<編號>.jpg（或 .png/.webp），建置時會自動換成圖片
- 可以重複執行：自動加的（data-auto）會先拿掉再重新加
同時輸出 photo-shotlist.csv（拍攝清單）。
用法：python3 scripts/add_photos.py
"""
import csv, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTS = os.path.join(ROOT, 'src', 'content', 'articles')

DIV = re.compile(r'<div class="photo-todo"([^>]*)>(.*?)</div>')
STEP_H = re.compile(r'^#{2,3} (步驟\s*\d+|第\s*\d+\s*步|第[一二三四五六七八九十]步)')

SKIP = ['頻率', '多久', '要花多久', '時間', '清單', '專業', '新手最常', '常見問題', '多少錢', '更換時機', '要換的']
RULES = [
    (['錯誤'], '錯誤做法 vs 正確做法對照（同一位置、左右並排）'),
    (['例子'], '實際案例處理前後對比（同角度、同光線）'),
    (['確認', '做完怎麼', '檢查'], '做完後的檢查方式示範（斜光／潑水／手摸）'),
    (['準備', '工具', '刷子之外'], '本篇工具平拍（全部擺在一起俯拍）'),
    (['判斷', '分辨', '嚴重程度', '是哪一種', '哪一種'], '不同狀況並排對照（輕微／中等／嚴重）'),
    (['為什麼', '原因', '從哪', '是什麼', '成因', '怎麼形成', '怎麼來'], '問題實況近拍'),
    (['位置', '哪些地方', '部位', '哪裡', '藏'], '容易出問題的位置標示（全車或局部標註）'),
    (['比較', '差在哪', '怎麼選', '選擇', '不同', '情況', '調整', '季節', '材質', '類型', '種類'], '不同情況／材質對照照'),
    (['預防', '習慣', '維持', '平常', '避免', '保養'], '平常預防做法的情境照'),
]


def kind(h2):
    if any(k in h2 for k in SKIP):
        return None
    for keys, desc in RULES:
        if any(k in h2 for k in keys):
            return desc
    return '這一段的示意照'


def topic_of(title):
    return re.split(r'[？?：]', title)[0].strip()


def fm_value(fm, key):
    m = re.search(rf'^{key}:\s*"?(.*?)"?\s*$', fm, re.M)
    return m.group(1) if m else ''


def process(path, rows):
    src = open(path, encoding='utf-8').read()
    _, fm, body = src.split('---', 2)
    area, slug, title = fm_value(fm, 'area'), fm_value(fm, 'slug'), fm_value(fm, 'title')
    topic = topic_of(title)

    # 1. 拿掉自動加的框；手寫框先換成暫存標記
    manual = []
    def strip(m):
        attrs, inner = m.group(1), m.group(2)
        if 'data-auto' in attrs:
            return '\x00DROP\x00'
        text = re.sub(r'^實拍待補(【\d+】)?：', '', inner)
        manual.append(text)
        return f'\x00M{len(manual)-1}\x00'
    body = DIV.sub(strip, body)
    body = re.sub(r'\n*\x00DROP\x00\n*', '\n\n', body)

    # 2. 逐行加框
    lines = body.split('\n')
    # 先找出每個 H2 段落的範圍，判斷要不要加
    h2_idx = [i for i, l in enumerate(lines) if l.startswith('## ')]
    plan = {}  # 行號 -> (說明, alt)
    for n, i in enumerate(h2_idx):
        end = h2_idx[n + 1] if n + 1 < len(h2_idx) else len(lines)
        sec = '\n'.join(lines[i:end])
        h = lines[i][3:].strip()
        if STEP_H.match(lines[i]):
            plan[i] = (f'{h} 的操作畫面（手部近拍）', f'{h}（{topic}）')
            continue
        has_step = any(STEP_H.match(l) for l in lines[i + 1:end] if l.startswith('### '))
        has_photo = '\x00M' in sec
        desc = kind(h)
        if desc and not has_step and not has_photo:
            plan[i] = (f'{desc}——{h}', f'{topic}：{h}')
    for i, l in enumerate(lines):
        if l.startswith('### ') and STEP_H.match(l):
            h = l[4:].strip()
            plan[i] = (f'{h} 的操作畫面（手部近拍）', f'{h}（{topic}）')

    out = []
    for i, l in enumerate(lines):
        out.append(l)
        if i in plan:
            desc, alt = plan[i]
            out += ['', f'\x00A{desc}\x01{alt}\x00']
    body = '\n'.join(out)

    # 3. 依出現順序編號、寫回
    counter = [0]
    def number(m):
        counter[0] += 1
        no = f'{counter[0]:02d}'
        tok = m.group(1)
        if tok.startswith('A'):
            desc, alt = tok[1:].split('\x01')
            auto = ' data-auto="1"'
        else:
            desc = manual[int(tok[1:])]
            alt = f'{topic}：{desc}'
            auto = ''
        alt = alt.replace('"', '')
        rows.append([area, slug, title, f'public/images/{area}/{slug}/{no}.jpg', desc])
        return f'<div class="photo-todo" data-file="{area}/{slug}/{no}" data-alt="{alt}"{auto}>實拍待補【{no}】：{desc}</div>'
    body = re.sub(r'\x00([AM][^\x00]*)\x00', number, body)
    body = re.sub(r'\n{3,}', '\n\n', body)
    open(path, 'w', encoding='utf-8').write('---' + fm + '---' + body)
    return counter[0]


rows = []
total = 0
for f in sorted(glob.glob(os.path.join(ARTS, '*.md'))):
    total += process(f, rows)
# 封面圖也列進拍攝清單
covers = []
for f in sorted(glob.glob(os.path.join(ARTS, '*.md'))):
    fm = open(f, encoding='utf-8').read().split('---', 2)[1]
    a, s, t = fm_value(fm, 'area'), fm_value(fm, 'slug'), fm_value(fm, 'title')
    covers.append([a, s, t, f'public/images/{a}/{s}/cover.jpg', f'封面：{topic_of(t)} 的問題實況照（橫式 16:9，畫面不要出現產品；列表縮圖、社群分享也用這張）'])
# 分區、組合、產品圖
site_rows = []
for key, name in re.findall(r"key: '(\w+)',\s*name: '([^']+)'", open(os.path.join(ROOT, 'src/data/areas.ts'), encoding='utf-8').read()):
    site_rows.append(['分區', key, name, f'public/images/areas/{key}.jpg', '分區主圖（橫式 16:9，首頁卡片與分區頁頂部）'])
for slug, name in re.findall(r"slug: '([\w-]+)',\s*name: '([^']+)'", open(os.path.join(ROOT, 'src/data/kits.ts'), encoding='utf-8').read()):
    site_rows.append(['組合', slug, name, f'public/images/kits/{slug}.jpg', '組合全家福（橫式，組合內產品排在一起）'])
for slug, name in re.findall(r"slug: '([\w-]+)',\s*name: '([^']+)'", open(os.path.join(ROOT, 'src/data/products.ts'), encoding='utf-8').read()):
    site_rows.append(['產品', slug, name, f'public/images/products/{slug}.jpg', '產品去背或白底圖（正方形，文章推薦卡與產品頁）'])
covers = site_rows + covers
with open(os.path.join(ROOT, 'photo-shotlist.csv'), 'w', encoding='utf-8-sig', newline='') as fp:
    w = csv.writer(fp)
    w.writerow(['分區', 'slug', '文章', '檔案位置', '拍什麼', '狀態'])
    gen_path = os.path.join(ROOT, 'public/images/.generated.txt')
    gen = set(open(gen_path, encoding='utf-8').read().split()) if os.path.exists(gen_path) else set()
    for r in covers + rows:
        base = r[3][len('public/'):-4]
        rel = base[len('images/'):]
        has = any(os.path.exists(os.path.join(ROOT, 'public', f'{base}.{e}')) for e in ('jpg', 'jpeg', 'png', 'webp'))
        st = ('已放品牌現有素材（可換實拍）' if rel in gen else '已放實拍') if has else '待補'
        w.writerow(r + [st])
print(f'{len(covers)} covers + {total} in-article photos')
