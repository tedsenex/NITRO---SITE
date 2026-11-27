"""把 dist/（目錄式網址）轉成可離線點擊的預覽版：每頁改成 .html、站內連結改相對路徑。
用法：python3 scripts/make_preview.py dist preview"""
import os, re, shutil, sys, posixpath
src, out = sys.argv[1], sys.argv[2]
shutil.rmtree(out, ignore_errors=True)
pages = {}  # url path -> output file path (posix, relative to out)
for d, _, fs in os.walk(src):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), src).replace(os.sep, '/')
        if rel.endswith('index.html'):
            url = '/' + rel[: -len('index.html')]
            target = 'index.html' if url == '/' else url.strip('/') + '.html'
            pages[url] = target
        elif rel == '404.html':
            pages['/404/'] = '404.html'
def map_url(u):
    path, frag = (u.split('#', 1) + [''])[:2]
    if path in pages: t = pages[path]
    elif path.rstrip('/') + '/' in pages: t = pages[path.rstrip('/') + '/']
    else: t = path.lstrip('/')
    return t + ('#' + frag if frag else '')
for d, _, fs in os.walk(src):
    for f in fs:
        sp = os.path.join(d, f)
        rel = os.path.relpath(sp, src).replace(os.sep, '/')
        if rel.endswith('.html'):
            url = '/' + rel[: -len('index.html')] if rel.endswith('index.html') else '/404/'
            dest = pages[url]
            here = posixpath.dirname(dest)
            s = open(sp, encoding='utf-8').read()
            def rep(m):
                attr, u = m.group(1), m.group(2)
                if not u.startswith('/') or u.startswith('//'): return m.group(0)
                r = posixpath.relpath(map_url(u).split('#')[0] or 'index.html', here or '.')
                frag = '#' + u.split('#', 1)[1] if '#' in u else ''
                return f'{attr}="{r}{frag}"'
            s = re.sub(r'(href|src)="([^"]*)"', rep, s)
            os.makedirs(os.path.join(out, here) if here else out, exist_ok=True)
            open(os.path.join(out, dest), 'w', encoding='utf-8').write(s)
        else:
            dp = os.path.join(out, rel); os.makedirs(os.path.dirname(dp), exist_ok=True); shutil.copy(sp, dp)
# 預覽主機保留底線開頭的路徑：_astro → assets
if os.path.isdir(os.path.join(out, '_astro')):
    os.rename(os.path.join(out, '_astro'), os.path.join(out, 'assets'))
    for d, _, fs in os.walk(out):
        for f in fs:
            if f.endswith('.html'):
                fp = os.path.join(d, f); t = open(fp, encoding='utf-8').read().replace('_astro/', 'assets/')
                open(fp, 'w', encoding='utf-8').write(t)
print(len(pages), 'pages ->', out)
