"""第二批（重生 20 張＋下一批 50 張）逐張手寫的畫面與場景。
格式：path -> (畫面, 場景, 人物 'N'無人/'H'只有手, 產品代號或 None, 構圖 key)
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M
import make_prompts_v4 as V

SHADE = '有遮蔭的路邊車位，白天，從車外拍'
RAININ = '雨天，從車內駕駛座往外看'
CABIN = '雨天的車內，駕駛座視角'
OUT = '騎樓旁有遮蔭的車位，白天，從車外拍'
SPRAY_CLOTH = ('一隻手把摺好的素色布拿在半空中，另一隻手拿著 @圖片1 噴瓶、噴嘴正對著這塊布、距離約 15 公分，'
               '看得到一道細霧打在布面上、布上有一塊濕痕；布還沒碰到表面，')

O = {
 # ---- 重生：內頁問題近拍（跟封面拉開） ----
 'images/glass/side-mirror-rain/01.jpg': ('從斜 45 度靠近看車外後照鏡的鏡面局部：鏡面上一顆顆細碎水珠與水痕佔滿畫面一半，倒影糊成一片，鏡殼邊緣與一小段車門入鏡。', '雨天的市區路邊', 'N', None, '問題近拍'),
 'images/glass/window-fog/01.jpg': ('擋風玻璃內側下緣的局部近看：玻璃內側一層細密白色水氣，近看看得到很多細小水珠，下方儀表板上緣與出風口入鏡，窗外景物完全看不清。', CABIN, 'N', None, '問題近拍'),
 'images/glass/water-spots/01.jpg': ('從斜側面靠近看擋風玻璃靠 A 柱的一角：玻璃上一點一點白色水垢圓斑，A 柱與車頂邊緣入鏡。', '室外有遮蔭處，白天', 'N', None, '問題近拍'),
 'images/glass/water-spots/03.jpg': ('從車外斜 45 度靠近看後座側窗玻璃的局部：玻璃外側一圈一圈白色礦物水垢環，窗框與一點門板入鏡。', '室外有遮蔭處，白天', 'N', None, '問題近拍'),

 # ---- 下一批：雨刷跳 ----
 'images/glass/wiper-chatter-after-coating/01.jpg': ('擋風玻璃外側的撥水層一半還在、一半已剝落：左半部雨水縮成圓水珠，右半部水攤成一片水膜，交界明顯。', RAININ, 'N', None, '情境照'),
 'images/glass/wiper-chatter-after-coating/02.jpg': ('左格：雨刷膠條近看，邊緣變硬、有小缺口、沾著黑色髒汙；右格：擋風玻璃表面撥水不均勻，一塊結水珠、一塊攤平。', SHADE, 'N', None, '對照照'),
 'images/glass/wiper-chatter-after-coating/04.jpg': ('雨刷臂立起來，一隻手扶著雨刷，另一隻手用沾濕的素色超纖布捏住膠條、順著膠條從一端擦到另一端，布上擦下一道黑色髒汙。', SHADE, 'H', None, '步驟操作'),
 'images/glass/wiper-chatter-after-coating/05.jpg': ('雨刷臂立起來，手指捏著雨刷膠條的邊緣輕輕彎一下，看得出膠條變硬、邊緣有小缺口、倒向一邊。', SHADE, 'H', None, '步驟操作'),
 'images/glass/wiper-chatter-after-coating/06.jpg': ('擋風玻璃已經沖濕，一隻手拿沾著白色去油膜粉的素色海綿在玻璃外側畫圈擦，海綿周圍有一層白色粉漿。', SHADE, 'H', None, '步驟操作'),
 'images/glass/wiper-chatter-after-coating/07.jpg': ('一隻手拿大片素色超纖布擦乾擋風玻璃外側的水，已擦過的區域乾淨透亮，還沒擦的區域留著水痕。', SHADE, 'H', None, '步驟操作'),
 'images/glass/wiper-chatter-after-coating/08.jpg': (SPRAY_CLOTH + '後方是乾淨、乾燥的擋風玻璃。', SHADE, 'H', '#A', '步驟操作'),
 'images/glass/wiper-chatter-after-coating/09.jpg': ('玻璃被潑濕，雨刷正在刷動，刷過的扇形範圍乾淨透明、沒有跳動的弧形水痕。', '白天，從車內駕駛座往外看', 'N', None, '情境照'),
 'images/glass/wiper-chatter-after-coating/10.jpg': ('兩格都是從車內往外看的擋風玻璃。左格：雨刷刷過留下一段一段的弧形水痕（雨刷在跳）；右格：雨刷刷過留下一整片薄薄的模糊水膜（刷不乾淨）。', RAININ, 'N', None, '對照照'),
 'images/glass/wiper-chatter-after-coating/11.jpg': ('雙手輕輕把雨刷臂從擋風玻璃上立起來，雨刷臂垂直立著，膠條朝向鏡頭。', SHADE, 'H', None, '檢查示範'),
 'images/glass/wiper-chatter-after-coating/12.jpg': ('一隻手拿素色噴瓶，把擋風玻璃外側噴濕，玻璃上布滿水，雨刷停在玻璃下緣。', SHADE, 'H', None, '檢查示範'),
 'images/glass/wiper-chatter-after-coating/13.jpg': ('洗車時，雨刷臂立起，一隻手拿濕的素色布順著雨刷膠條擦，旁邊引擎蓋上有洗車泡沫與水。', '自家門口洗車，白天', 'H', None, '情境照'),
 'images/glass/wiper-chatter-after-coating/14.jpg': ('兩格都是從車內往外看的擋風玻璃。左格：雨刷刷過留下一段一段弧形水痕；右格：同一位置雨刷刷過後玻璃乾淨透明、水珠均勻滾落。', RAININ, 'N', None, '前後對比'),
 'images/glass/wiper-chatter-after-coating/15.jpg': ('左格：擋風玻璃上撥水補了一層又一層，表面一塊塊油亮不均、水珠大小亂七八糟；右格：撥水均勻的擋風玻璃，水珠大小一致、均勻分布。', '雨後，室外', 'N', None, '錯誤對照'),
 'images/glass/wiper-chatter-after-coating/16.jpg': ('擋風玻璃外側剛沖濕，整面水均勻攤平成一層薄水膜，沒有任何一塊結水珠（代表油膜已經去乾淨），引擎蓋上放著一塊素色海綿。', SHADE, 'N', None, '情境照'),
 # ---- 下一批：雨天後照鏡 ----
 'images/glass/side-mirror-rain/02.jpg': ('隔著布滿雨水的前側窗看左側後照鏡，鏡面布滿細碎水珠，倒影裡後方的機車與車輛模糊成一片。', '雨天的市區路邊，從車內駕駛座往左看', 'N', None, '情境照'),
 'images/glass/side-mirror-rain/04.jpg': (SPRAY_CLOTH + '布的後方是車外後照鏡的鏡面。', '雨停後有遮蔭的路邊車位，白天，從車外拍', 'H', '#6', '步驟操作'),
 'images/glass/side-mirror-rain/05.jpg': ('一隻手拿小水杯往車外後照鏡的鏡面潑一點水，水在鏡面上縮成一塊一塊、沒辦法攤平。', OUT, 'H', None, '步驟操作'),
 'images/glass/side-mirror-rain/06.jpg': ('一隻手拿沾著白色去油膜粉的小塊素色海綿，在濕的車外後照鏡鏡面上輕輕畫圈，鏡面上有一層白色粉漿。', OUT, 'H', None, '步驟操作'),
 'images/glass/side-mirror-rain/07.jpg': ('一隻手拿摺好的素色布在車外後照鏡鏡面上擦開撥水劑，另一隻手握著 @圖片1 噴瓶垂在一旁（這一刻不噴）。', OUT, 'H', '#A', '步驟操作'),
 'images/glass/side-mirror-rain/08.jpg': ('隔著乾淨的前側窗看左側後照鏡，鏡面乾淨透亮、沒有霧、沒有條紋，倒影裡後方街景清楚。', '白天，從車內駕駛座往左看', 'N', None, '情境照'),
 'images/glass/side-mirror-rain/09.jpg': ('車外後照鏡近景：烤漆鏡殼光亮，表面有均勻的小圓水珠（上過保養的樣子），鏡面乾淨。', '雨後的路邊', 'N', None, '情境照'),
 'images/glass/side-mirror-rain/10.jpg': ('車外後照鏡的鏡面蒙上一層均勻的白霧（不是水珠），倒影一片模糊，鏡殼表面有細小露水。', '清晨潮濕的路邊', 'N', None, '情境照'),
 'images/glass/side-mirror-rain/11.jpg': ('兩格都是車外後照鏡淋到水的近景。左格：一般鏡面，水縮成一顆顆圓水珠；右格：原廠親水鏡，水攤成一層均勻薄水膜、倒影清楚。', '雨天的路邊', 'N', None, '對照照'),
 'images/glass/side-mirror-rain/12.jpg': ('一根手指按下駕駛座車門扶手上的後照鏡加熱按鈕（按鈕只有簡單圖示、沒有文字），窗外的後照鏡上有雨水。', '雨天，車內駕駛座', 'H', None, '情境照'),
 'images/glass/side-mirror-rain/13.jpg': ('一隻手拿素色噴瓶往車外後照鏡的鏡面噴水，水在鏡面上變成圓圓的水珠、正往下滑落。', OUT, 'H', None, '檢查示範'),
 'images/glass/side-mirror-rain/14.jpg': ('從駕駛座往左看，前側窗玻璃布滿水珠與油膜，透過側窗看到的後照鏡也一片模糊。', '雨天的市區路邊，車內', 'N', None, '情境照'),
 'images/glass/side-mirror-rain/15.jpg': ('兩格都是同一面車外後照鏡、同一角度。左格：鏡面布滿細碎水珠、倒影模糊；右格：水珠很少、倒影清楚。', '雨天的路邊', 'N', None, '前後對比'),
 'images/glass/side-mirror-rain/16.jpg': ('兩格都是車外後照鏡淋到雨的近景。左格：原廠親水層被去掉，雨水變成一顆顆凌亂水珠、倒影更模糊；右格：保留親水層，水攤成均勻薄膜、倒影清楚。', '雨天的路邊', 'N', None, '錯誤對照'),
 # ---- 下一批：車窗起霧 ----
 'images/glass/window-fog/02.jpg': ('擋風玻璃內側起霧：上半部一整片白霧，下緣靠近出風口的一條已經開始變清楚。', CABIN, 'N', None, '情境照'),
 'images/glass/window-fog/03.jpg': ('一根手指按下中控台空調面板上的冷氣按鈕，按鈕上的小指示燈亮起；按鈕只有簡單圖示、沒有文字。前方擋風玻璃內側起霧。', CABIN, 'H', None, '步驟操作'),
 'images/glass/window-fog/04.jpg': ('一根手指按下空調面板上的前擋除霧按鈕（擋風玻璃形狀的圖示、沒有文字），前方擋風玻璃下緣的霧正在散開。', CABIN, 'H', None, '步驟操作'),
 'images/glass/window-fog/05.jpg': ('一根手指按下空調面板上的外循環按鈕（車子外面一個箭頭的圖示、沒有文字）。', CABIN, 'H', None, '步驟操作'),
 'images/glass/window-fog/06.jpg': ('一隻手轉動空調面板上的溫度旋鈕，旋鈕刻度只有藍到紅的色條、沒有數字。', CABIN, 'H', None, '步驟操作'),
 'images/glass/window-fog/07.jpg': ('從車內看後擋風玻璃：玻璃內側起霧，電熱線附近的霧正一條條散開，露出一道道清楚的橫線。', '雨天的車內，往後看', 'N', None, '情境照'),
 'images/glass/window-fog/08.jpg': ('擋風玻璃外側起霧：雨刷刷過的扇形範圍已經清楚，扇形外面仍是一層白霧。', '潮濕的早晨，從車內駕駛座往外看', 'N', None, '情境照'),
 'images/glass/window-fog/09.jpg': ('一隻手拿乾淨的素色超纖布擦擋風玻璃內側，擦過的區域清楚透亮，還沒擦的地方有一層淡淡油霧。', '白天的車內，駕駛座', 'H', None, '情境照'),
 'images/glass/window-fog/10.jpg': ('左格：冬天濕冷的早晨，車窗內側起一層霧；右格：夏天雨後開著冷氣，車窗外側起一層霧、表面有細小水珠。兩格都是駕駛座看出去的擋風玻璃。', '車內駕駛座', 'N', None, '對照照'),
 'images/glass/window-fog/12.jpg': ('擋風玻璃有輕微霧氣，雨刷正在運作，前方的車距離拉得很遠。', '雨天的市區道路，從車內駕駛座往外看', 'N', None, '情境照'),
 'images/glass/window-fog/13.jpg': ('擋風玻璃內側上有一小塊剛哈氣形成的圓形白霧，邊緣正在快速散去，周圍玻璃清楚；畫面裡沒有人臉、沒有嘴巴。', '白天的車內，駕駛座', 'N', None, '檢查示範'),
 'images/glass/window-fog/14.jpg': ('副駕駛座前方的手套箱打開，一隻手拿著剛抽出來的舊冷氣濾網，濾網褶片上積滿灰塵與碎葉。', '白天的車內，副駕駛座', 'H', None, '情境照'),
 'images/glass/window-fog/15.jpg': ('車內腳踏墊上有積水，一把濕的素色雨傘收起來倒放在腳踏墊上滴水，旁邊車窗內側有輕微霧氣。', '雨天的車內', 'N', None, '情境照'),
 'images/glass/window-fog/16.jpg': ('擋風玻璃外側有一層薄霧，雨刷正刷過，刷過的地方水珠均勻滾落、視線立刻清楚。', '夏天雨後，從車內駕駛座往外看', 'N', None, '情境照'),
 'images/glass/window-fog/18.jpg': ('兩格都是擋風玻璃內側近看。左格：被手擦過的霧面，留下一道道油膩的指痕與擦痕；右格：用乾淨素色布擦過，玻璃清楚、沒有擦痕。', '白天的車內', 'N', None, '錯誤對照'),
 # ---- 下一批：玻璃水垢 ----
 'images/glass/water-spots/02.jpg': ('從斜 45 度靠近看擋風玻璃中段：乾掉的白色水垢圓斑一圈一圈，背景是引擎蓋。', '室外有遮蔭處，白天', 'N', None, '問題近拍'),
 'images/glass/water-spots/05.jpg': ('一台轎車停在騎樓下的陰影裡，擋風玻璃沒有被太陽直射，車旁地上放著洗車水桶與素色海綿。', '騎樓下，白天', 'N', None, '情境照'),
 'images/glass/water-spots/06.jpg': ('一隻手拿接著水管的素色噴頭，把擋風玻璃整面沖濕，水流覆蓋玻璃。', OUT, 'H', None, '步驟操作'),
 'images/glass/water-spots/07.jpg': ('一隻手拿沾著白色粉漿的素色海綿，在濕的擋風玻璃上有白色水垢的地方畫圈擦，海綿周圍有白色粉漿。', OUT, 'H', None, '步驟操作'),
 'images/glass/water-spots/08.jpg': ('擋風玻璃剛被清水沖過，大部分的水均勻攤開，只剩一兩處白色斑點還看得到，一根手指指著那處斑點。', OUT, 'H', None, '步驟操作'),
 'images/glass/water-spots/09.jpg': ('一隻手拿水管噴頭沖洗擋風玻璃下緣、雨刷與引擎蓋交界，白色殘粉跟著水流沖下來。', OUT, 'H', None, '步驟操作'),
}


def prompt_for(path):
    txt, scene, ppl, code, fk = O[path]
    refs = [M.PROD_REF[code]] if code else []
    if code:
        txt += (f'手上的清潔用品就是 @圖片1 的 NITRO {M.PROD_NAME[code]}：瓶身造型、顏色與標籤照 @圖片1 如實還原，不重新設計、不鏡像；'
                f'@圖片1 只參考產品外觀，不沿用它的背景與打光。')
    people = V.NOHUMAN if ppl == 'N' else V.HANDS
    tools = ('除了 NITRO 產品原本的標籤，其他毛巾、刷子都是素色無標籤，不出現其他品牌的瓶子。' if refs
             else ('工具一律素色無標籤。' if ppl == 'H' else ''))
    p = (f'【畫面】{txt}\n【場景】{scene}。\n' +
         V.TAIL.format(frame=V.FRAME[fk], tools=tools, people=people, intact=V.INTACT))
    return p, refs
