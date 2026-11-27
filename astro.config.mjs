// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { fileURLToPath } from 'node:url';
import { fillPhotos } from './scripts/fill-photos.mjs';

// 正式網域：上線前改這裡（目前假設 nitro.tw，待確認）
const SITE = process.env.SITE_URL || 'https://nitro.tw';

// 建置完成後，把有照片的「實拍待補」框換成圖片
const photos = {
  name: 'nitro-photos',
  hooks: {
    'astro:build:done': ({ dir, logger }) => {
      const n = fillPhotos(fileURLToPath(dir), fileURLToPath(new URL('./public', import.meta.url)));
      logger.info(`photos filled: ${n}`);
    },
  },
};

export default defineConfig({
  site: SITE,
  trailingSlash: 'always',
  build: { format: 'directory' },
  integrations: [sitemap({ filter: (page) => !page.includes('/404') }), photos],
});
