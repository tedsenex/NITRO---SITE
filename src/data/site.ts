// 全站設定：品牌資料、常用連結、UTM 規則
// 連結來源：NITRO-品牌運營資料「常用連結」分頁（2026-11-20 讀取）

export const SITE = {
  name: 'NITRO 曬車男孩',
  shortName: 'NITRO',
  tagline: '懶人車主的保養問題解答站',
  description:
    '一般車主會遇到的洗車、玻璃、內裝、塑料、輪胎保養問題，第一句就給答案。由 NITRO 曬車男孩主理人整理，台灣製造的車用保養品牌。',
  company: 'Senex Co., Ltd.',
  author: '曬車男孩主理人',
  locale: 'zh-TW',
  // 新客折扣碼：運營表若更新請同步改這裡（只顯示在產品卡，不放標題與答案框）
  // 條件來源：品牌運營資料「優惠組合ING」2026-11（新客首購，滿 $950 折 $100）
  newCustomerCode: 'N95',
  newCustomerOffer: '滿 $950 折 $100',
  // 預覽版顯示「實拍待補」框；正式上線前設 SHOW_PHOTO_TODO=false 建置
  showPhotoTodo: (import.meta.env.SHOW_PHOTO_TODO ?? 'true') !== 'false',
  links: {
    shop: 'https://nitro5.cc/shop',
    line: 'https://nitro5.cc/line',
    retarget: 'https://nitro5.cc/rt',
    instagram: 'https://www.instagram.com/nitro5.cc/',
    shopee: 'https://shopee.tw/nitro.55',
  },
};

// UTM：每顆導購按鈕都帶。若測出 nitro5.cc 短網址轉址會吃掉參數，
// 把 APPEND_UTM 留 true、改用 1shop 原始網址即可。
export const APPEND_UTM = true;

export type CtaPosition = 'top' | 'mid' | 'sticky' | 'product' | 'kit' | 'area' | 'home';

export function withUtm(url: string, campaign: string, content: string): string {
  if (!APPEND_UTM) return url;
  const [base, hash] = url.split('#');
  const sep = base.includes('?') ? '&' : '?';
  const params = new URLSearchParams({
    utm_source: 'nitro_guide',
    utm_medium: 'content',
    utm_campaign: campaign,
    utm_content: content,
  }).toString();
  return `${base}${sep}${params}${hash ? '#' + hash : ''}`;
}

export const fmt = (n: number) => `NT$${n.toLocaleString('en-US')}`;
