// 建置完成後：把「實拍待補」框換成真正的照片（public/images/<data-file>.jpg 等存在時）
// 由 astro.config.mjs 的 build:done 呼叫，也可以單獨跑：node scripts/fill-photos.mjs dist
import fs from 'node:fs';
import path from 'node:path';

const EXTS = ['jpg', 'jpeg', 'png', 'webp'];
const DIV = /<div class="photo-todo" data-file="([^"]+)" data-alt="([^"]*)"[^>]*>.*?<\/div>/g;

function walk(dir, out = []) {
  for (const f of fs.readdirSync(dir)) {
    const p = path.join(dir, f);
    if (fs.statSync(p).isDirectory()) walk(p, out);
    else if (p.endsWith('.html')) out.push(p);
  }
  return out;
}

export function fillPhotos(distDir, publicDir) {
  let filled = 0;
  for (const file of walk(distDir)) {
    const html = fs.readFileSync(file, 'utf8');
    const next = html.replace(DIV, (all, base, alt) => {
      const ext = EXTS.find((e) => fs.existsSync(path.join(publicDir, 'images', `${base}.${e}`)));
      if (!ext) return all;
      filled++;
      return `<figure class="shot"><img src="/images/${base}.${ext}" alt="${alt}" loading="lazy" decoding="async"></figure>`;
    });
    if (next !== html) fs.writeFileSync(file, next);
  }
  return filled;
}

if (process.argv[1] && process.argv[1].endsWith('fill-photos.mjs')) {
  const dist = process.argv[2] || 'dist';
  console.log(`filled ${fillPhotos(dist, 'public')} photos`);
}
