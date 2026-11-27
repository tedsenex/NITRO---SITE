// 組合資料：取自運營表「優惠組合ING」＋「常用連結」（2026-11-20 讀取）
// 價格顯示規則（公平交易法 §21）：不用刪除線；只有「單買加總」大於組合價時才並列比較。

import { productByCode, type AreaKey } from './products';

export interface Kit {
  slug: string;            // /kits/{slug}/
  name: string;
  situation: string;       // 情境標題（給 /kits/ 頁當 H1）
  intro: string;
  price: number;
  items: string[];         // 產品代號，依「清→護」順序
  gifts: string;
  shopUrl: string;
  areas: AreaKey[];
}

export const KITS: Kit[] = [
  {
    slug: 'clear-glass',
    name: '玻璃清晰組合',
    situation: '雨天夜裡擋風玻璃糊成一片，要一次處理好',
    intro: '先清、再去油膜、最後上撥水。三瓶照順序用，一次把雨天視線問題處理完。',
    price: 789,
    items: ['#6', '#99', '#A'],
    gifts: '超纖布、免運',
    shopUrl: 'https://nitro5.cc/glass',
    areas: ['glass'],
  },
  {
    slug: 'rainy-day',
    name: '雨天專業防護組合',
    situation: '常跑高速、雨季開很多，要長效的玻璃鍍膜',
    intro: '玻璃清潔加長效玻璃鍍膜，車身再補一層撥水。適合長時間開車、常跑高速公路的人。',
    price: 1799,
    items: ['#5', '#6', '#As', '#A'],
    gifts: '超纖布、輪圈刷、防潑水收納包',
    shopUrl: 'https://nitro.1shop-app.com/vip#Type=Product&ID=vEg6odmj75ZMLxOYkNA3BXpV',
    areas: ['glass'],
  },
  {
    slug: 'interior-care',
    name: '內裝必備組',
    situation: '皮椅、中控台想自己清乾淨再保養',
    intro: '內裝清潔劑先清，隱者鍍膜再護。皮革、塑料、中控台都適用。',
    price: 717,
    items: ['#3', '#H'],
    gifts: '超纖布、免運',
    shopUrl: 'https://nitro.1shop-app.com/products/interiorset',
    areas: ['interior'],
  },
  {
    slug: 'plastic-restore',
    name: '塑膠白化還原劑 買一送一',
    situation: '保桿、飾條、後視鏡殼曬到發白',
    intro: '兩瓶入，一台車的外部塑料做完還有剩，2 到 4 週補一次剛好用得完。',
    price: 549,
    items: ['#8'],
    gifts: '帶柄海綿 2 個、免運',
    shopUrl: 'https://nitro5.cc/no8',
    areas: ['trim'],
  },
  {
    slug: 'tire-shine',
    name: '快乾輪胎鍍膜 2 瓶入',
    situation: '輪胎變咖啡色、看起來很舊',
    intro: '兩瓶入，一瓶自己用、一瓶放後車廂，洗完車順手擦。',
    price: 865,
    items: ['#1'],
    gifts: '帶柄海綿 2 個、免運',
    shopUrl: 'https://nitro5.cc/tirecoating',
    areas: ['wheels'],
  },
  {
    slug: 'wheel-basic',
    name: '輪圈必備組',
    situation: '輪圈黑黑的、輪胎也想一起顧',
    intro: '輪圈清潔劑先把煞車粉洗掉，輪胎鍍膜再把輪胎擦回黑色。',
    price: 717,
    items: ['#2', '#1'],
    gifts: '海綿、輪框刷、免運',
    shopUrl: 'https://nitro.1shop-app.com/products/tirecoatset',
    areas: ['wheels'],
  },
  {
    slug: 'lazy-kit',
    name: '懶人組',
    situation: '只想買兩瓶，車外跟車內都顧到',
    intro: '使徒顧車外的光澤與撥水，隱者顧車內皮革與塑料。洗完車各擦一次就好。',
    price: 865,
    items: ['#A', '#H'],
    gifts: '超纖布、免運',
    shopUrl: 'https://nitro.1shop-app.com/products/2set',
    areas: ['paint', 'interior'],
  },
  {
    slug: 'alpha-kit',
    name: '極致組',
    situation: '車身摸起來粗粗的，想清乾淨再上一層撥水',
    intro: '異獸先把鐵粉清掉，使徒再補撥水與光澤，隱者順手顧車內。車外車內一次到位。',
    price: 955,
    items: ['#X', '#A', '#H'],
    gifts: '超纖布、洗車手套、免運',
    shopUrl: 'https://nitro.1shop-app.com/products/alpha3',
    areas: ['paint', 'wheels'],
  },
  {
    slug: 'full-clean',
    name: '全面清潔組',
    situation: '第一次自己洗車，想把清潔用品一次買齊',
    intro: '輪胎、輪圈、內裝、玻璃、車身細縫五個位置各一瓶，先把「清」這一步配齊。',
    price: 999,
    items: ['#2', '#1', '#3', '#6', '#5'],
    gifts: '帶柄海綿、超纖布、輪圈刷',
    shopUrl: 'https://nitro.1shop-app.com/products/cleanset',
    areas: ['wheels', 'interior', 'glass'],
  },
  {
    slug: 'wax-duo',
    name: '喚新美容蠟 2 入',
    situation: '白車黑痕、水痕一直冒出來，想常備一瓶',
    intro: '清潔、去汙、上蠟一步完成。兩瓶入，一瓶在家、一瓶放車上，看到黑痕就擦。',
    price: 865,
    items: ['#7'],
    gifts: '帶柄海綿 2 個、免運',
    shopUrl: 'https://nitro.my1shop.com/no7',
    areas: ['paint'],
  },
];

export const kitBySlug = (slug: string) => {
  const k = KITS.find((x) => x.slug === slug);
  if (!k) throw new Error(`Unknown kit ${slug}`);
  return k;
};

// 單買加總：用運營表售價加總。只有比組合價高才回傳，否則回 null（不做比較）。
// 單品重複（如 2 瓶入）時以件數計：items 只列一次，這裡用 multiplier 處理。
// #8 的售價本身就是兩瓶入價格，所以不放進來。
const MULTI: Record<string, number> = { 'tire-shine': 2, 'wax-duo': 2 };

export function kitSinglesTotal(k: Kit): number | null {
  const n = MULTI[k.slug] ?? 1;
  const sum = k.items.reduce((s, c) => s + productByCode(c).price, 0) * n;
  return sum > k.price ? sum : null;
}
