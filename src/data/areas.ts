import type { AreaKey } from './products';

export interface Area {
  key: AreaKey;
  name: string;
  headline: string;   // 分區頁 H1
  intro: string;      // 分區頁開頭答案句
  kit: string;        // 分區主推組合 slug
  products: string[]; // 分區相關產品代號（清→護）
}

export const AREAS: Area[] = [
  {
    key: 'glass',
    name: '玻璃',
    headline: '玻璃保養：油膜、水痕、雨天看不清',
    intro: '雨天看不清，九成是擋風玻璃上的油膜。先清潔、再去油膜、最後上撥水，順序對了，一次就能把視線救回來。',
    kit: 'clear-glass',
    products: ['#6', '#99', '#A', '#As'],
  },
  {
    key: 'interior',
    name: '內裝',
    headline: '內裝清潔：皮椅、中控台、座椅髒汙',
    intro: '內裝保養只有兩步：先用中性清潔劑把髒汙帶走，再用鍍膜護住皮革與塑料。跳過清潔直接上保養品，只會把髒東西封在裡面。',
    kit: 'interior-care',
    products: ['#3', '#H'],
  },
  {
    key: 'trim',
    name: '塑料飾條',
    headline: '塑料飾條：保桿、飾條、後視鏡殼發白',
    intro: '車外黑色塑料發白，是日曬讓表面老化變乾。清乾淨後用還原劑補回顏色，再定期保養，就不會一直白回來。',
    kit: 'plastic-restore',
    products: ['#5', '#8'],
  },
  {
    key: 'wheels',
    name: '輪胎輪圈',
    headline: '輪胎輪圈：輪胎變色、輪圈黑汙、煞車粉',
    intro: '輪圈的黑汙大多是煞車粉，輪胎變咖啡色是橡膠老化與髒汙。輪圈用專用清潔劑洗，輪胎清完上一層鍍膜，整台車的精神就回來了。',
    kit: 'tire-shine',
    products: ['#2', '#X', '#1'],
  },
  {
    key: 'paint',
    name: '外觀漆面',
    headline: '外觀漆面：柏油、鐵粉、水痕、光澤',
    intro: '漆面問題先分清楚是「髒」還是「沒保護」。柏油、鐵粉、黑痕用對應的清潔劑處理，乾淨之後再用噴蠟或撥水鍍膜補上保護。',
    kit: 'lazy-kit',
    products: ['#4', '#X', '#5', '#7', '#A', '#O'],
  },
];

export const areaByKey = (k: string) => {
  const a = AREAS.find((x) => x.key === k);
  if (!a) throw new Error(`Unknown area ${k}`);
  return a;
};
