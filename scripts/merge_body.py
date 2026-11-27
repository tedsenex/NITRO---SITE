"""把 bodies/<檔名>.md（keypoints + 長文內文）合併進 src/content/articles/<檔名>.md
- 移除舊欄位：why、photos、stepsTitle、steps、mistakes、compare
- 在 faq: 前插入 keypoints
- 內文接在 frontmatter 後面（取代原本內文）
用法：python3 scripts/merge_body.py [檔名 ...]（不給就處理 bodies/ 全部）"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BODIES = os.path.join(ROOT, 'bodies')
ARTS = os.path.join(ROOT, 'src', 'content', 'articles')
DROP = {'why', 'photos', 'stepsTitle', 'steps', 'mistakes', 'compare', 'keypoints'}


def strip_keys(fm: str) -> str:
    out, skip = [], False
    for line in fm.split('\n'):
        m = re.match(r'^([A-Za-z]+):', line)
        if m:
            skip = m.group(1) in DROP
        if not skip:
            out.append(line)
    return '\n'.join(out)


def merge(name: str):
    src = open(os.path.join(BODIES, name), encoding='utf-8').read()
    kp, body = src.split('---BODY---', 1)
    art_path = os.path.join(ARTS, name)
    art = open(art_path, encoding='utf-8').read()
    _, fm, _old = art.split('---', 2)
    fm = strip_keys(fm.strip('\n'))
    fm = fm.replace('\nfaq:', '\n' + kp.strip('\n') + '\nfaq:', 1)
    open(art_path, 'w', encoding='utf-8').write('---\n' + fm.strip('\n') + '\n---\n\n' + body.strip('\n') + '\n')
    print('merged', name)


names = sys.argv[1:] or sorted(f for f in os.listdir(BODIES) if f.endswith('.md'))
for n in names:
    merge(n)
