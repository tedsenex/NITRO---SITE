"""第三批：重做 6 張瑕疵＋下一批 50 張（sheet 第 62–112 列，85 已生成除外）。
格式：path -> (畫面, 場景, 'N'無人/'H'只有手, 產品代號(str/tuple/None), 構圖 key)
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M
import make_prompts_v4 as V

V.FRAME['三格對照'] = '左、中、右三格並排對照，三格同一角度、同一光線、同一距離，中間兩條細白分隔線；三格的狀態要一眼看出由輕到重。'
V.FRAME['手部特寫'] = '第一人稱手部特寫：比一般手部近拍更靠近，畫面只有手、工具與被處理的那一小塊表面，動作正在進行。'
V.FRAME['步驟操作'] = '第一人稱手部近拍：鏡頭就在操作者眼睛的位置，看得到手、前臂、工具與被處理的表面，動作正在進行。'
V.FRAME['檢查示範'] = '第一人稱手部近拍，示範做完後怎麼檢查（斜看反光、潑水看或手摸），被檢查的表面清楚。'

SHADE = '有遮蔭的路邊車位，白天，站在車頭前方從車外拍'
OUT = '騎樓旁有遮蔭的車位，白天，站在車外拍（不在車內）'
RAININ = '雨天，從車內駕駛座往外看'
CABIN = '白天的車內，駕駛座視角'
SPRAY_CLOTH = ('一隻手把摺好的素色布拿在半空中，另一隻手拿著 @圖片1 噴瓶、噴嘴正對著這塊布、距離約 15 公分，'
               '看得到一道細霧打在布面上、布上有一塊濕痕；布還沒碰到表面，')

# 重做（path -> parent asset）
REDO_PARENT = {
 'images/glass/wiper-chatter-after-coating/01.jpg': 12868,
 'images/glass/wiper-chatter-after-coating/05.jpg': 12922,
 'images/glass/wiper-chatter-after-coating/08.jpg': 12919,
 'images/glass/side-mirror-rain/04.jpg': 12881,
 'images/glass/side-mirror-rain/07.jpg': 12886,
 'images/glass/window-fog/01.jpg': 12864,
}

O = {
 # ---------- 重做 6 張 ----------
 'images/glass/wiper-chatter-after-coating/01.jpg': ('擋風玻璃正中間有一條清楚的分界：左半邊的撥水層還在，雨水縮成密密麻麻的小圓水珠；右半邊撥水層已經掉了，雨水攤成一整片模糊的水膜，後方街景糊掉。兩邊差異一眼就看得出來。', RAININ, 'N', None, '情境照'),
 'images/glass/wiper-chatter-after-coating/05.jpg': ('雨刷臂立起來，膠條仍然裝在雨刷臂上（雨刷臂從玻璃下緣的轉軸一路連到膠條，沒有拆下來）；一隻手扶著雨刷臂，另一隻手的手指捏著膠條邊緣輕輕彎一下，看得出膠條變硬、邊緣有小缺口、倒向一邊。', SHADE, 'H', None, '步驟操作'),
 'images/glass/wiper-chatter-after-coating/08.jpg': (SPRAY_CLOTH + '布的後方是車外的引擎蓋與乾燥的擋風玻璃（人站在車頭前方，不在車內）。', SHADE, 'H', '#A', '步驟操作'),
 'images/glass/side-mirror-rain/04.jpg': (SPRAY_CLOTH + '布的後方是車外後照鏡的鏡面。', '雨停後有遮蔭的路邊車位，白天，站在車外拍', 'H', '#6', '步驟操作'),
 'images/glass/side-mirror-rain/07.jpg': ('一隻手拿摺好的素色布在車外後照鏡鏡面上擦開撥水劑，另一隻手握著 @圖片1 噴瓶垂在畫面下緣（這一刻不噴）。', OUT, 'H', '#A', '步驟操作'),
 'images/glass/window-fog/01.jpg': ('擋風玻璃內側下緣的局部近看：玻璃內側蒙著一整片均勻、不透明的白色霧氣（像對玻璃哈氣後的霧面，不是雨滴、不是一顆顆水珠），窗外街景完全看不清、只透出模糊色塊；下方儀表板上緣與出風口入鏡。', '雨天的車內，駕駛座視角', 'N', None, '問題近拍'),

 # ---------- 水垢 water-spots 10–19 ----------
 'images/glass/water-spots/10.jpg': ('擋風玻璃剛沖完清水，一隻手拿乾的大片素色超纖布由上往下擦乾，擦過的地方乾淨透亮、沒有水痕，還沒擦的地方掛著水滴。', OUT, 'H', None, '步驟操作'),
 'images/glass/water-spots/11.jpg': ('引擎蓋上靠近擋風玻璃處並排放著三樣東西：一瓶素色無標籤的白醋玻璃瓶、一小袋素色無字的檸檬酸粉、一團灰色鋼絲絨；後方擋風玻璃上有一點一點白色水垢。', OUT, 'N', None, '情境照'),
 'images/glass/water-spots/12.jpg': ('一台銀色轎車的斜前方 3/4 角度：擋風玻璃上緣與左右兩側（雨刷刷不到的地方）、前側窗下緣、車外後照鏡鏡面都有一點一點白色水垢，雨刷刷過的扇形範圍相對乾淨。', '室外有遮蔭處，白天', 'N', None, '位置標示'),
 'images/glass/water-spots/13.jpg': ('三格都是同一面擋風玻璃的同一塊局部。左格（輕微）：淡淡的少量白點；中格（中等）：清楚的白點與一圈一圈水痕；右格（嚴重）：密密麻麻的白色水垢斑，有些連成一片。', '室外有遮蔭處，白天', 'N', None, '三格對照'),
 'images/glass/water-spots/14.jpg': ('擋風玻璃已經完全乾燥，一根手指在玻璃表面輕輕滑過檢查是否平滑，斜光下玻璃乾淨、看不到白點或白圈。', OUT, 'H', None, '檢查示範'),
 'images/glass/water-spots/15.jpg': ('從車頭前方斜看擋風玻璃：小雨打在剛上完撥水的玻璃上，雨水縮成大小一致的圓水珠，正順著玻璃往下滾，玻璃本身乾淨沒有白點。', '小雨的路邊，白天', 'N', None, '情境照'),
 'images/glass/water-spots/16.jpg': ('雨停後，一隻手拿乾淨的素色超纖布擦掉擋風玻璃上緣與 A 柱旁（雨刷刷不到的地方）殘留的水珠，雨刷停在玻璃下緣。', '雨後轉晴的路邊車位，白天，站在車外拍', 'H', None, '情境照'),
 'images/glass/water-spots/17.jpg': ('兩格都是同一面擋風玻璃上緣與右側、同一角度。左格：洗車後自然風乾，玻璃上緣與兩側布滿白色水垢點；右格：處理完，同一位置清澈透亮、沒有白點。', '室外有遮蔭處，白天', 'N', None, '前後對比'),
 'images/glass/water-spots/18.jpg': ('左格（錯誤）：大太陽直射下洗到一半的車，擋風玻璃上的水已經乾成一圈一圈白色水痕；右格（正確）：同一台車停在騎樓陰影下洗，擋風玻璃濕潤均勻、沒有乾掉的水痕。', '白天，室外', 'N', None, '錯誤對照'),
 'images/glass/water-spots/19.jpg': ('一台轎車停在騎樓下有遮蔭的車位，上方沒有冷氣機滴水、旁邊沒有灑水器，擋風玻璃乾淨無水垢；畫面另一側的露天車位上，一台車的引擎蓋與玻璃被冷氣滴水滴出一點一點水痕。', '騎樓下，白天', 'N', None, '情境照'),

 # ---------- 玻璃保養順序 glass-care-order ----------
 'images/glass/glass-care-order/cover.jpg': ('站在車頭前方斜看一台轎車的擋風玻璃外側的問題實況：玻璃上同時有一層灰塵與一坨乾掉的鳥屎、斜光下泛著油膜的彩色油光、雨刷刷不到的上緣有一點一點白色水垢與雨痕。文章「擋風玻璃保養順序」的封面。畫面中不出現任何清潔用品或工具，只呈現問題本身。', '室外有遮蔭處，陰天', 'N', None, '封面'),
 'images/glass/glass-care-order/01.jpg': ('擋風玻璃外側的局部近看，同一塊玻璃上看得到三層髒汙：最外面一層灰塵與一小坨乾掉的鳥屎、中間一層斜光下泛彩色的油膜與白色水垢點、玻璃本身乾淨完整。', '室外有遮蔭處，白天', 'N', None, '問題近拍'),
 'images/glass/glass-care-order/02.jpg': ('一隻手用摺好的素色超纖布在擋風玻璃外側畫圈擦掉灰塵，擦過的地方乾淨，另一隻手握著 @圖片1 噴瓶垂在一旁（這一刻不噴）。', SHADE, 'H', '#6', '步驟操作'),
 'images/glass/glass-care-order/03.jpg': ('擋風玻璃已經沖濕、雨刷立起來，一隻手拿沾著白色去油膜粉的素色海綿，在玻璃左下角一個小區塊畫圈擦，海綿周圍有一圈白色粉漿，其他區塊還沒擦。', SHADE, 'H', None, '步驟操作'),
 'images/glass/glass-care-order/04.jpg': ('引擎蓋靠近擋風玻璃處由左到右排成一列三樣東西：左邊 @圖片1、中間一罐素色無標籤的去油膜粉罐與一塊素色海綿、右邊 @圖片2，三樣間距相同、正面朝向鏡頭。', SHADE, 'N', ('#6', '#A'), '情境照'),
 'images/glass/glass-care-order/05.jpg': ('一隻手拿摺好的素色布在乾燥乾淨的擋風玻璃外側擦開撥水，另一隻手握著 @圖片1 噴瓶垂在畫面下緣（這一刻不噴）。', SHADE, 'H', '#A', '步驟操作'),
 'images/glass/glass-care-order/07.jpg': ('一隻手拿摺好的素色布，順著後擋風玻璃上一條條橫向除霧電熱線的方向輕輕橫向擦後擋外側，後擋下緣與尾門入鏡。', '有遮蔭的路邊車位，白天，站在車尾後方拍', 'H', None, '情境照'),
 'images/glass/glass-care-order/08.jpg': ('兩格都是擋風玻璃外側、同一角度。左格：每天露天停車，玻璃上一層灰塵、落葉碎屑與鳥屎；右格：停室內車位，玻璃只有一點點灰、整體乾淨。', '白天', 'N', None, '對照照'),
 'images/glass/glass-care-order/09.jpg': ('三格都是從車內駕駛座往外看的擋風玻璃。左格：玻璃上有灰塵、指紋與一坨鳥屎；中格：下雨時雨刷刷完還是一片霧霧的水痕（有油膜）；右格：雨水攤成一片不會滾（撥水已經掉了）。', '白天，車內駕駛座', 'N', None, '三格對照'),
 'images/glass/glass-care-order/10.jpg': ('一隻手拿裝清水的小水杯往乾燥的擋風玻璃潑水：左半邊（剛去完油膜）水攤成一層均勻薄水膜，右半邊（上完撥水）水縮成一顆顆圓水珠往下滾。', SHADE, 'H', None, '檢查示範'),
 'images/glass/glass-care-order/11.jpg': ('雨刷臂立起來（膠條仍裝在雨刷臂上），一根手指沿著雨刷膠條的邊緣滑過檢查，膠條柔軟完整、沒有裂開或缺角，後方是乾淨的擋風玻璃。', SHADE, 'H', None, '情境照'),
 'images/glass/glass-care-order/12.jpg': ('兩格都是站在車頭前方斜看同一台車的擋風玻璃、同一角度、陰天。左格：保養前，玻璃灰濛濛、有油光與白色水垢點；右格：完整保養後，玻璃清透，表面掛著大小一致的圓水珠。', '陰天的路邊車位', 'N', None, '前後對比'),
 'images/glass/glass-care-order/13.jpg': ('兩格都是雨中從車頭前方斜看擋風玻璃。左格（錯誤：沒去油膜就上撥水）：玻璃上一塊塊油亮的油影，水珠大小不一、有的攤平有的成珠；右格（正確：去油膜後再上撥水）：整片水珠大小一致、均勻分布。', '小雨的路邊，白天', 'N', None, '錯誤對照'),

 # ---------- 去油膜 oil-film-removal ----------
 'images/glass/oil-film-removal/01.jpg': ('兩格都是同一面擋風玻璃剛被潑上一桶清水、同一角度。左格（有油膜）：水縮成大大小小的水珠與一塊一塊的水塊；右格（去完油膜）：水攤成一整片均勻的薄水膜。', SHADE, 'N', None, '前後對比'),
 'images/glass/oil-film-removal/02.jpg': ('雨天從駕駛座往外看：雨刷剛刷過，擋風玻璃上留下一條一條弧形水痕，整片霧霧的，前方的車與騎樓都看不清楚。', RAININ, 'N', None, '情境照'),
 'images/glass/oil-film-removal/03.jpg': ('三格都是同一面擋風玻璃潑水後的同一塊局部。左格（輕微）：水大致攤開，只有零星小水珠；中格（中等）：一半攤開、一半縮成水塊；右格（嚴重）：整面縮成大大小小的水珠與水塊，完全攤不開。', SHADE, 'N', None, '三格對照'),
 'images/glass/oil-film-removal/05.jpg': ('車停在騎樓下的陰影裡，一隻手的手背輕輕貼在擋風玻璃外側試溫度，玻璃乾燥、沒有被太陽直射。', OUT, 'H', None, '步驟操作'),
 'images/glass/oil-film-removal/06.jpg': ('兩支雨刷臂都已經立起來，一隻手拿接著水管的素色噴頭，把整面擋風玻璃沖濕，連雨刷平常蓋住的下緣也沖到。', OUT, 'H', None, '步驟操作'),
 'images/glass/oil-film-removal/07.jpg': ('一隻手拿著濕的素色海綿，另一隻手拿一罐素色無標籤的粉罐，往海綿上倒一小撮白色去油膜粉；海綿下方是沖濕的擋風玻璃。', OUT, 'H', None, '步驟操作'),
 'images/glass/oil-film-removal/08.jpg': ('一隻手拿水管噴頭沖一下剛擦完的那一塊玻璃：這一塊的水攤成均勻薄水膜，旁邊還沒擦的區塊水仍縮成一顆顆水珠，交界清楚。', OUT, 'H', None, '步驟操作'),
 'images/glass/oil-film-removal/09.jpg': ('一隻手拿水管噴頭，大量清水沖過擋風玻璃側邊的膠條與 A 柱縫隙，白色殘粉被水沖下來流到引擎蓋上。', OUT, 'H', None, '步驟操作'),
 'images/glass/oil-film-removal/10.jpg': ('從車內駕駛座往外看乾燥的擋風玻璃，一根手指隔著玻璃指著外側一小塊漏擦、殘留的白色粉痕，其他地方清透。', CABIN, 'H', None, '檢查示範'),
 'images/glass/oil-film-removal/11.jpg': ('沾著白色去油膜粉的素色海綿貼在濕的擋風玻璃上畫圈，海綿周圍一圈白色粉漿與水，看得到手指壓在海綿上的力道。', OUT, 'H', None, '手部特寫'),
 'images/glass/oil-film-removal/12.jpg': ('中雨中從駕駛座往外看：剛去完油膜、沒有上撥水的擋風玻璃，雨水攤成一層均勻透明的水膜，雨刷停著，前方街景仍然清楚。', RAININ, 'N', None, '情境照'),
 'images/glass/oil-film-removal/13.jpg': ('兩格都是擋風玻璃下緣與雨刷噴水嘴的近景、同一角度。左格（錯誤：雨刷水加洗碗精）：噴嘴周圍與玻璃下緣留著乾掉的白色泡沫殘漬；右格（正確：清水或玻璃專用雨刷精）：同一位置乾淨。', SHADE, 'N', None, '錯誤對照'),
 'images/glass/oil-film-removal/14.jpg': ('引擎蓋打開，一隻手拿一瓶素色無標籤的清水瓶，往雨刷水箱的注水口倒水，注水口蓋子打開。', '有遮蔭的路邊車位，白天，引擎蓋打開，站在車頭前方拍', 'H', None, '情境照'),

 # ---------- 撥水劑怎麼選 water-repellent-choice ----------
 'images/glass/water-repellent-choice/cover.jpg': ('雨天從駕駛座往外看、擋風玻璃沒有撥水的問題實況：雨水攤成一整片模糊水膜，雨刷剛刷過又馬上糊掉，前方車輛與街景看不清楚。文章「玻璃撥水劑怎麼選」的封面。畫面中不出現任何清潔用品或工具，只呈現問題本身。', RAININ, 'N', None, '封面'),
 'images/glass/water-repellent-choice/01.jpg': ('從斜 45 度靠近看擋風玻璃外側的局部：左邊上過撥水，雨水縮成圓圓的水珠；右邊沒上撥水，雨水攤平成一片，交界清楚。', '小雨的路邊，白天', 'N', None, '問題近拍'),
 'images/glass/water-repellent-choice/02.jpg': ('引擎蓋上由左到右排成一列三樣東西：左邊 @圖片1、中間 @圖片2、右邊一瓶素色無標籤的雨刷精，三樣間距相同、正面朝向鏡頭，後方是乾淨的擋風玻璃。', SHADE, 'N', ('#A', '#As'), '情境照'),
 'images/glass/water-repellent-choice/03.jpg': ('雨天行駛中從駕駛座往外看：上過撥水的擋風玻璃上，雨水縮成圓水珠被風往上、往兩側吹走，雨刷停著，前方道路清楚。', '雨天的市區道路，行駛中，車內駕駛座', 'N', None, '情境照'),
 'images/glass/water-repellent-choice/05.jpg': ('擋風玻璃剛去完油膜、擦乾，一根手指在玻璃上劃過確認完全乾燥、沒有水痕，旁邊引擎蓋上放著摺好的素色超纖布。', SHADE, 'H', None, '步驟操作'),
 'images/glass/water-repellent-choice/06.jpg': (SPRAY_CLOTH + '布的後方是車外乾燥的擋風玻璃（人站在車頭前方，不在車內）。', SHADE, 'H', '#A', '步驟操作'),
 'images/glass/water-repellent-choice/07.jpg': ('擋風玻璃分成左右兩半：一隻手拿摺好的素色布在駕駛座那一半橫向擦開撥水，擦過的地方微微濕亮，副駕那一半還沒擦。', SHADE, 'H', None, '步驟操作'),
 'images/glass/water-repellent-choice/08.jpg': ('一隻手拿另一條乾淨的素色超纖布把擋風玻璃擦到完全透明，用過的那條布摺好放在引擎蓋上。', SHADE, 'H', None, '步驟操作'),
 'images/glass/water-repellent-choice/09.jpg': ('車停在騎樓陰影下，一隻手拿乾的素色超纖布把已經乾淨乾燥的擋風玻璃最後再輕擦一遍，玻璃清透、沒有水痕。', OUT, 'H', None, '步驟操作'),
 'images/glass/water-repellent-choice/10.jpg': ('一隻手拿包著素色超纖布的小方塊鍍膜塊，在擋風玻璃駕駛座那一半用井字方向薄薄塗開，塗過的地方有一層薄薄的濕亮痕；@圖片1 放在引擎蓋上。', SHADE, 'H', '#As', '步驟操作'),
 'images/glass/water-repellent-choice/11.jpg': ('擋風玻璃駕駛座那一半剛塗完鍍膜，表面泛起一層非常淡、均勻的薄霧，一隻手拿著鍍膜塊停在半空中等待；@圖片1 放在引擎蓋上。', SHADE, 'H', '#As', '步驟操作'),
 'images/glass/water-repellent-choice/12.jpg': ('一隻手拿乾淨的素色超纖布擦掉擋風玻璃上的鍍膜殘留：擦過的地方完全透明，還沒擦的一小塊有淡淡的白霧與彩虹紋。', SHADE, 'H', None, '步驟操作'),
 'images/glass/water-repellent-choice/13.jpg': ('剛做完玻璃鍍膜的轎車停在騎樓下，雨刷停在下緣沒有開，騎樓外正在下雨，車子在遮蔽下保持乾燥。', '雨天的騎樓下', 'N', None, '情境照'),
 'images/glass/water-repellent-choice/14.jpg': ('兩格都是雨天從駕駛座往外看的擋風玻璃。左格（市區通勤）：市區街道、車速慢，玻璃上的圓水珠停在原地；右格（常跑高速）：高速公路上，水珠被風往上吹散、玻璃幾乎沒有水。', '雨天，車內駕駛座', 'N', None, '對照照'),
}

NEW_PATHS = [p for p in O if p not in REDO_PARENT]


def prompt_for(path):
    txt, scene, ppl, code, fk = O[path]
    codes = [code] if isinstance(code, str) else list(code or [])
    refs = [M.PROD_REF[c] for c in codes]
    if len(codes) == 1:
        txt += (f'手上（或畫面中）的清潔用品就是 @圖片1 的 NITRO {M.PROD_NAME[codes[0]]}：瓶身造型、顏色與標籤照 @圖片1 如實還原，'
                f'不重新設計、不鏡像；@圖片1 只參考產品外觀，不沿用它的背景與打光。')
    elif codes:
        names = '、'.join(f'@圖片{i+1} 是 NITRO {M.PROD_NAME[c]}' for i, c in enumerate(codes))
        txt += f'{names}：每一瓶的造型、顏色與標籤照參考圖如實還原，不重新設計、不鏡像、不互相混合；參考圖只參考產品外觀，不沿用背景與打光。'
    people = V.NOHUMAN if ppl == 'N' else V.HANDS
    tools = ('除了 NITRO 產品原本的標籤，其他瓶罐、毛巾、海綿都是素色無標籤，不出現其他品牌。' if refs
             else ('工具一律素色無標籤。' if ppl == 'H' else ''))
    if any(k in scene for k in ('車外', '車頭前方', '車尾後方')) and '車內' not in scene.replace('不在車內', ''):
        scene += '。' + V.EXTERIOR.rstrip('。')
    p = (f'【畫面】{txt}\n【場景】{scene}。\n' +
         V.TAIL.format(frame=V.FRAME[fk], tools=tools, people=people, intact=V.INTACT))
    return p, refs


if __name__ == '__main__':
    out = []
    for p in list(REDO_PARENT) + NEW_PATHS:
        pr, refs = prompt_for(p)
        out.append({'path': p, 'parent': REDO_PARENT.get(p), 'prompt': pr, 'refs': refs})
    json.dump(out, open('/tmp/batch3.json', 'w'), ensure_ascii=False, indent=0)
    print(len(out), len(NEW_PATHS), max(len(x['prompt']) for x in out))
