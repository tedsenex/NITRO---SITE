import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// 問題文章：版型固定，內容全部寫在 frontmatter，模板負責排版與導購位置。
// nitro-seo-geo skill 產出時照這個欄位輸出即可。
const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),                       // 車主會打的問句
    description: z.string().max(120),        // meta description
    area: z.enum(['glass', 'interior', 'trim', 'wheels', 'paint']),
    slug: z.string(),                        // 英文短代碼
    code: z.string(),                        // utm_content 用的文章代碼
    answer: z.string(),                      // 答案框 40–60 字
    kit: z.string().optional(),              // 主推組合 slug（與 buy 擇一）
    buy: z.string().optional(),              // 主推單品代號（例：#4）
    products: z.array(z.string()),           // 文中提到的產品代號
    published: z.coerce.date(),
    updated: z.coerce.date(),
    // 長文版：內容寫在 Markdown 內文（H2/H3），以下舊欄位改為選填，未改寫的舊文仍可顯示
    why: z.array(z.string()).default([]),    // 為什麼會這樣（段落）
    photos: z.array(z.string()).default([]), // 需要補的實拍（說明文字）
    stepsTitle: z.string().default('怎麼處理'),
    steps: z.array(z.object({ name: z.string(), text: z.string() })).default([]),
    mistakes: z.array(z.object({ name: z.string(), text: z.string() })).default([]),
    keypoints: z.array(z.string()).default([]), // 重點整理（3–5 點），顯示在目錄上方
    compare: z
      .object({
        caption: z.string(),
        rows: z.array(z.object({ method: z.string(), fit: z.string(), note: z.string() })),
      })
      .optional(),
    faq: z.array(z.object({ q: z.string(), a: z.string() })),
    related: z.array(z.string()).default([]), // 其他文章 slug
    sources: z.array(z.object({ title: z.string(), url: z.string().url() })).default([]), // 參考資料
  }).refine((d) => d.kit || d.buy, { message: 'kit 或 buy 至少要填一個' }),
});

export const collections = { articles };
