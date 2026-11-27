// 圖片：照片放在 public/images/<分區>/<slug>/，封面叫 cover.jpg（.jpeg/.png/.webp 也可以）
import fs from 'node:fs';
import path from 'node:path';

const EXTS = ['jpg', 'jpeg', 'png', 'webp'];
const PUB = path.join(process.cwd(), 'public');

/** 找 public/images/<base>.<副檔名>，有就回傳網址，沒有回傳 null */
export function findImage(base: string): string | null {
  for (const ext of EXTS) {
    if (fs.existsSync(path.join(PUB, 'images', `${base}.${ext}`))) return `/images/${base}.${ext}`;
  }
  return null;
}

export const coverOf = (area: string, slug: string) => findImage(`${area}/${slug}/cover`);
