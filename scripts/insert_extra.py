"""把 extras/<name>.md 插進 src/content/articles/<name>.md 內文。
插在「## 最常見的錯誤」那一段前面；找不到就接在最後。已插過（有 <!-- extra --> 標記）就先拿掉舊的再插。
用法：python3 scripts/insert_extra.py [name.md ...]（不給就處理 extras/ 全部）
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRAS = os.path.join(ROOT, 'extras')
ARTS = os.path.join(ROOT, 'src', 'content', 'articles')
MARK_S, MARK_E = '<!-- extra -->', '<!-- /extra -->'


def run(name):
    extra = open(os.path.join(EXTRAS, name), encoding='utf-8').read().strip()
    path = os.path.join(ARTS, name)
    src = open(path, encoding='utf-8').read()
    src = re.sub(re.escape(MARK_S) + r'.*?' + re.escape(MARK_E) + r'\n*', '', src, flags=re.S)
    block = f'{MARK_S}\n\n{extra}\n\n{MARK_E}\n\n'
    m = re.search(r'^## (最常見的錯誤|常見錯誤)', src, re.M)
    if m:
        src = src[:m.start()] + block + src[m.start():]
    else:
        src = src.rstrip() + '\n\n' + block
    open(path, 'w', encoding='utf-8').write(src)
    print('inserted', name)


names = sys.argv[1:] or sorted(os.listdir(EXTRAS))
for n in names:
    run(n if n.endswith('.md') else n + '.md')
