// JSON-LD 產生器。全部從資料檔產生，頁面上看到的內容與結構化資料一致。
import { SITE } from './site';
import type { Product } from './products';
import type { Kit } from './kits';

export const abs = (site: URL | undefined, path: string) => new URL(path, site ?? 'https://nitro.tw').toString();

export function organization(site?: URL) {
  return {
    '@type': 'Organization',
    '@id': abs(site, '/#org'),
    name: SITE.name,
    alternateName: ['NITRO', '曬車男孩', SITE.company],
    url: abs(site, '/'),
    logo: abs(site, '/logo-512.png'),
    email: SITE.email,
    description: '台灣製造的車用保養品牌，主打清→護兩步、5 分鐘完成的懶人保養。',
    sameAs: [SITE.links.instagram, SITE.links.shopee, SITE.links.shop],
  };
}

export function website(site?: URL) {
  return {
    '@type': 'WebSite',
    '@id': abs(site, '/#website'),
    name: SITE.name,
    url: abs(site, '/'),
    inLanguage: SITE.locale,
    publisher: { '@id': abs(site, '/#org') },
  };
}

export function breadcrumbs(site: URL | undefined, items: { name: string; path: string }[]) {
  return {
    '@type': 'BreadcrumbList',
    itemListElement: items.map((it, i) => ({
      '@type': 'ListItem',
      position: i + 1,
      name: it.name,
      item: abs(site, it.path),
    })),
  };
}

export function article(site: URL | undefined, a: { title: string; description: string; path: string; published: Date; updated: Date; image?: string | null }) {
  return {
    '@type': 'Article',
    headline: a.title,
    description: a.description,
    mainEntityOfPage: abs(site, a.path),
    datePublished: a.published.toISOString().slice(0, 10),
    dateModified: a.updated.toISOString().slice(0, 10),
    inLanguage: SITE.locale,
    author: { '@type': 'Person', name: SITE.author, url: abs(site, '/about/') },
    publisher: { '@id': abs(site, '/#org') },
    ...(a.image ? { image: abs(site, a.image) } : {}),
  };
}

export function faqPage(faq: { q: string; a: string }[]) {
  return {
    '@type': 'FAQPage',
    mainEntity: faq.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };
}

export function howTo(name: string, steps: { name: string; text: string }[]) {
  return {
    '@type': 'HowTo',
    name,
    step: steps.map((s, i) => ({ '@type': 'HowToStep', position: i + 1, name: s.name, text: s.text })),
  };
}

// 產品摘要（product snippet）：本站不能直接結帳，所以不標成商家商品。
export function product(site: URL | undefined, p: Product) {
  return {
    '@type': 'Product',
    name: p.name,
    sku: p.code,
    description: p.summary,
    brand: { '@type': 'Brand', name: 'NITRO 曬車男孩' },
    url: abs(site, `/products/${p.slug}/`),
    offers: {
      '@type': 'Offer',
      price: p.price,
      priceCurrency: 'TWD',
      availability: 'https://schema.org/InStock',
      url: p.shopUrl,
    },
  };
}

export function kitList(site: URL | undefined, k: Kit, items: Product[]) {
  return {
    '@type': 'ItemList',
    name: k.name,
    itemListElement: items.map((p, i) => ({
      '@type': 'ListItem',
      position: i + 1,
      url: abs(site, `/products/${p.slug}/`),
      name: p.name,
    })),
  };
}

export function graph(...nodes: object[]) {
  return { '@context': 'https://schema.org', '@graph': nodes };
}
