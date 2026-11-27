"""第三批自檢後重做 17 張。"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import batch3_overrides as B
G = 'images/glass/'
FIX = {
 'water-spots/10.jpg': ('站在車頭前方從車外看擋風玻璃外側：玻璃剛沖完清水，一隻手拿乾的大片素色超纖布由上往下擦乾，擦過的地方乾淨透亮、沒有水痕，還沒擦的地方掛著水滴；畫面下方是引擎蓋。', None),
 'water-spots/13.jpg': ('三格都是同一面擋風玻璃的同一塊局部，玻璃完整、沒有任何裂痕或碎紋，白點都是乾掉的水漬、不是破裂。左格（輕微）：淡淡的少量白點；中格（中等）：清楚的白點與一圈一圈水痕；右格（嚴重）：密密麻麻的白色水垢斑，有些連成一片霧白。', None),
 'water-spots/17.jpg': ('兩格都是同一面深色擋風玻璃的上緣與右側、同一角度，兩格必須明顯不同。左格：洗車後自然風乾，玻璃上緣與兩側布滿密密麻麻、清楚可見的白色水垢點與一圈圈白色水痕，在深色玻璃上很顯眼；右格：處理完，同一位置完全清澈透亮，一個白點都沒有。', None),
 'water-spots/18.jpg': ('兩格並排、同一台深色轎車。左格：大太陽直射下洗到一半，擋風玻璃上的水已經乾成一圈一圈明顯的白色水痕；右格：同一台車停在騎樓陰影下洗，擋風玻璃濕潤均勻、沒有乾掉的水痕。', None),
 'glass-care-order/02.jpg': ('站在車頭前方從車外看擋風玻璃外側：一隻手用摺好的素色超纖布在玻璃外側畫圈擦掉灰塵，擦過的地方乾淨，另一隻手握著 @圖片1 噴瓶垂在一旁（這一刻不噴）；畫面下方是引擎蓋與雨刷。', None),
 'glass-care-order/07.jpg': ('站在車尾後方從車外看：一隻手拿摺好的素色布，順著後擋風玻璃上一條條清楚可見的細細橫向除霧電熱線方向，輕輕橫向擦後擋外側；後擋下緣、尾門與後保桿上緣入鏡。', None),
 'glass-care-order/09.jpg': ('三格都是從車內駕駛座往外看同一面擋風玻璃，三格的問題完全不同、一眼分得出來。左格（只是髒）：晴天，玻璃乾燥，上面有一層灰塵、幾個指紋印與一坨白色鳥屎；中格（有油膜）：下雨，雨刷剛刷過，玻璃上留下一條一條弧形、油亮模糊的水痕；右格（撥水掉了）：下雨，雨刷沒動，雨水攤成一整片均勻的薄水膜往下流，一顆水珠都沒有。', None),
 'glass-care-order/13.jpg': ('兩格都是雨中從車頭前方斜看擋風玻璃，兩格必須明顯不同。左格是沒去油膜就上撥水的結果：玻璃上一塊塊油亮的油影，水珠大小不一、有的攤平有的成珠；右格是先去油膜再上撥水的結果：整片水珠大小一致、均勻分布。', None),
 'oil-film-removal/01.jpg': ('兩格都是同一面擋風玻璃剛被潑上一桶清水、同一角度，兩格必須明顯不同。左格（有油膜）：水縮成大大小小、形狀不規則的水珠與一塊一塊的水塊，水塊之間露出乾的玻璃；右格（去完油膜）：水攤成一整片連續、均勻、透明的薄水膜，看不到任何一顆水珠。', None),
 'oil-film-removal/08.jpg': ('站在車頭前方從車外看擋風玻璃外側（不是側窗）：一隻手拿水管噴頭往擋風玻璃噴水，左半邊剛擦完油膜，水攤成一整片均勻的薄水膜；右半邊還沒擦，水縮成一顆顆水珠；兩邊交界是一條清楚的直線。', None),
 'oil-film-removal/13.jpg': ('兩格都是擋風玻璃下緣與雨刷噴水嘴的近景、同一角度。左格是雨刷水加了洗碗精的結果：噴嘴周圍與玻璃下緣留著乾掉的白色泡沫殘漬；右格是只用清水或玻璃專用雨刷精的結果：同一位置乾淨。', None),
 'water-repellent-choice/05.jpg': (None, None),
 'water-repellent-choice/06.jpg': (None, None),
 'water-repellent-choice/08.jpg': (None, None),
 'water-repellent-choice/11.jpg': (None, None),
 'water-repellent-choice/12.jpg': ('站在車頭前方從車外看擋風玻璃外側：一隻手拿乾淨的素色超纖布擦掉玻璃上的鍍膜殘留，擦過的地方完全透明，還沒擦的一小塊有淡淡的白霧與彩虹紋；畫面下方是引擎蓋。', None),
 'water-repellent-choice/13.jpg': ('剛做完玻璃鍍膜的轎車停在騎樓下，兩支雨刷平放貼在擋風玻璃下緣（沒有立起來），騎樓外正在下雨，車子在遮蔽下保持乾燥；畫面中沒有任何行人或騎士。', None),
}
d = {x['path']: x for x in json.load(open('/tmp/batch3.json'))}
out = []
for k, (txt, _) in FIX.items():
    p = G + k
    t = list(B.O[p])
    if txt: t[0] = txt
    B.O[p] = tuple(t)
    prompt, refs = B.prompt_for(p)
    out.append({'path': p, 'parent': d[p]['asset'], 'refs': refs, 'prompt': prompt, 'oldfn': d[p]['fn']})
json.dump(out, open('/tmp/batch3b.json', 'w'), ensure_ascii=False)
print(len(out))
