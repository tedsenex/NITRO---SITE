"""產生 Apple Box 生圖提示詞（中文）給待補圖片清單。
每張圖：畫面主體（依文章段落與步驟說明）＋場景與光＋構圖＋器材段＋寫實約束。
器材段依 cine-look-prompt：ALEXA 35 + Master Prime 50 / Master Macro 100 + Glimmerglass 1/8。
輸出 /tmp/prompts.json（與待補清單同順序）。
"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 每篇文章的主體設定：(主體, 問題時的樣子, 場景)
S = {
 'glass-care-order': ('轎車擋風玻璃', '玻璃表面有灰塵、雨痕與一層淡淡油膜，水潑上去一塊一塊攤開', '室外有遮蔭的車位，陰天'),
 'glass-coating-haze': ('轎車擋風玻璃', '玻璃上殘留鍍膜液，出現白霧、彩虹紋與一片片油影', '陰涼的室內車庫，門口自然光'),
 'glass-inside-haze': ('擋風玻璃內側', '內側玻璃一層灰白油霧與手指擦過的弧形擦痕，逆光時特別明顯', '車內駕駛座視角，白天'),
 'glass-oil-film-removal': ('轎車擋風玻璃', '玻璃上有油膜，雨水攤成不規則水膜，雨刷刷過留下一條條模糊帶', '室外陰天'),
 'glass-side-mirror-rain': ('車外後照鏡與前側窗', '下雨時鏡面布滿細碎水珠，倒影模糊看不清後方', '雨天的市區道路旁'),
 'glass-water-repellent-choice': ('轎車擋風玻璃', '雨水在玻璃上攤平，視線模糊', '雨天的市區道路'),
 'glass-water-spots': ('轎車擋風玻璃與側窗', '玻璃上一點一點白色水垢圓斑，乾的時候在斜光下特別明顯', '室外，晴天'),
 'glass-window-fog': ('車內擋風玻璃', '內側玻璃起一整片白霧，前方街景模糊', '雨天車內駕駛座視角'),
 'glass-wiper-chatter-after-coating': ('擋風玻璃與雨刷', '雨刷刷過時跳動，留下一段一段的弧形水痕', '雨天，車內往外看'),
 'glass-wiper-still-blurry': ('擋風玻璃與雨刷', '雨刷刷完仍留下一條條水痕與一片模糊水膜', '雨天傍晚，車內往外看'),
 'interior-dashboard-streaks': ('汽車中控台與儀表板', '黑色儀表板表面一條條擦痕與霧斑，陽光斜照時明顯', '車內，白天'),
 'interior-fabric-seat-stains': ('灰色布面汽車座椅', '椅面上有咖啡色汙漬與一圈深色水痕邊緣', '車內，車門打開，白天'),
 'interior-leather-seat-care': ('黑色皮革汽車座椅', '皮面變乾、出現細紋與磨損亮面', '車內，車門打開，白天'),
 'interior-mold-odor': ('汽車內裝（座椅、地毯、冷氣出風口）', '皮椅縫線處有細小白色霉點，地毯潮濕', '車內，雨季的陰天'),
 'interior-pet-hair': ('汽車後座布椅', '後座布面卡滿淺色短毛，旁邊有泥巴腳印', '車內後座，白天'),
 'interior-spilled-drink': ('汽車副駕駛座布椅', '椅面上一攤剛打翻的奶茶，杯子倒在旁邊', '車內，白天'),
 'interior-sticky-steering-wheel': ('黑色皮革方向盤', '常握的 9 點、3 點位置變亮、顏色變深，看起來油油的', '車內駕駛座，白天'),
 'interior-suede-alcantara': ('黑色麂皮（Alcantara）方向盤與座椅', '常握位置的絨毛被壓扁、發亮、顏色變深', '車內駕駛座，白天'),
 'interior-sunscreen-stains': ('黑色皮革座椅與門板扶手', '皮面上一塊塊白白霧霧的防曬乳痕跡', '車內，夏天白天'),
 'interior-touchscreen': ('汽車中控觸控螢幕', '黑色螢幕上布滿指紋與油汙，陽光下反光看不清', '車內，白天'),
 'paint-bird-droppings': ('深色轎車引擎蓋', '車漆上一坨半乾的白色鳥屎，周圍有一圈霧狀痕跡', '室外停車場，晴天'),
 'paint-dull-after-wash': ('深灰色轎車車身', '剛洗完的車漆看起來霧霧的、倒影模糊不清', '室外，晴天'),
 'paint-iron-fallout': ('白色轎車車身下緣與車尾', '白色車漆上一點一點細小的橘色、咖啡色鐵鏽點', '室外，陰天'),
 'paint-outdoor-parking': ('露天停放的轎車', '車頂與引擎蓋的漆面被曬到褪色、霧化，旁邊有落葉', '台灣市區的露天停車場，大太陽'),
 'paint-qd-spray-how-to': ('深色轎車引擎蓋', '剛洗完還濕著的漆面，殘留一顆顆水珠與淡淡水痕，光澤不夠深', '有遮蔭的車位，白天'),
 'paint-sticker-residue': ('轎車車身與後擋玻璃', '撕掉貼紙後留下一塊白色殘膠，上面黏著灰塵變成灰黑色', '室外有遮蔭的車位'),
 'paint-tar-bugs': ('白色轎車車頭與車門下緣', '保險桿上黏著蟲屍，車門下緣有一顆顆黑色柏油點', '室外，晴天'),
 'paint-water-spots-paint': ('黑色轎車引擎蓋', '車漆上一圈一圈白色水痕，陽光下像斑點', '室外，晴天'),
 'paint-wax-vs-coating': ('深色轎車引擎蓋', '淋過水後漆面上布滿大小不一的圓水珠，有些區域水珠飽滿、有些區域水攤成一片', '有遮蔭的車位，白天'),
 'paint-white-car-black-streaks': ('白色轎車車身側面', '後照鏡下方、門把下方流下一條條黑色雨痕', '室外，雨後陰天'),
 'trim-chrome-trim': ('車窗下緣的電鍍鍍鉻飾條', '鏡面般的飾條變得霧霧的，上面有一點一點白色水痕', '室外，陰天'),
 'trim-faded-plastic-restore': ('一台銀色轎車的前保險桿下緣與車門下方的黑色未烤漆塑料飾條', '黑色塑料曬到發白、灰灰的、摸起來粗，旁邊的烤漆車身是正常顏色，對比清楚', '室外，陰天'),
 'trim-heat-gun': ('發白的黑色保險桿塑料', '塑料灰白粗糙', '車庫內'),
 'trim-new-car-trim-care': ('新車的黑色塑料飾條（保險桿下緣、輪拱、雨刷蓋板）', '深黑色、完整無白化', '室外，晴天'),
 'trim-rubber-seals': ('車門框與窗框的黑色橡膠膠條', '膠條灰白、變乾、表面粗糙，溝槽卡著細沙', '車門打開，白天'),
 'trim-tire-shine-vs-restorer': ('輪胎側壁與旁邊的黑色塑料保險桿', '塑料發白、輪胎變咖啡色', '室外，白天'),
 'trim-wax-on-trim': ('保險桿邊緣與門下的黑色塑料飾條', '黑色塑料紋路裡卡著白色蠟漬，形成一條條白痕', '室外有遮蔭的車位'),
 'trim-wheel-arch-mud': ('輪拱內側與葉子板下緣黑色塑料', '卡滿乾掉的泥巴與泥沙，變成灰白色一片', '室外，雨後'),
 'trim-whitening-comes-back': ('保險桿下緣黑色塑料', '還原過的塑料又慢慢泛灰變白', '室外，晴天'),
 'trim-wiper-cowl-mirror': ('雨刷蓋板、黑色後照鏡殼與水箱罩', '黑色塑料曬到灰白，格柵裡卡著樹葉與灰塵', '室外，晴天'),
 'wheels-brake-dust': ('五輻銀色鋁合金輪圈', '輪圈表面與輪輻內側覆蓋一層黑灰色煞車粉', '室外，白天'),
 'wheels-iron-fallout-color': ('銀色鋁合金輪圈', '輪圈表面有褐色小點，噴上藥劑後流下紫紅色液體', '室外，陰天'),
 'wheels-sidewall-cracks': ('汽車輪胎側壁', '橡膠側壁上一條條細細的龜裂紋路', '室外，白天'),
 'wheels-tire-browning': ('汽車輪胎側壁', '黑色輪胎側壁蒙上一層很淡的灰褐色霧面氧化膜，黑色底仍看得出來，像舊輪胎褪色發灰帶一點褐；顏色很克制，不是橘色、不是黃色、不是泥土', '室外，白天'),
 'wheels-tire-coating-how-often': ('汽車輪胎側壁', '輪胎側壁顏色變灰、一塊深一塊淺', '室外，白天'),
 'wheels-tire-shine-oil-vs-water': ('汽車輪胎與葉子板下緣', '擦了油性輪胎油的輪胎油亮，葉子板下緣被甩上黑色油點', '室外，白天'),
 'wheels-wash-wheels-first': ('汽車輪圈與車身下緣', '洗輪圈的黑色髒水往下流，濺到車門下緣', '自家門口洗車，陰天'),
 'wheels-wheel-brush': ('五輻鋁合金輪圈', '輪輻縫隙與輪圈內側卡滿黑灰色煞車粉，深處特別髒', '室外，白天'),
 'wheels-wheel-cleaning-frequency': ('前輪與後輪的鋁合金輪圈', '前輪明顯比後輪黑，覆蓋煞車粉', '室外，白天'),
 'wheels-wheel-types-care': ('四個不同材質的汽車輪圈（銀色烤漆鋁圈、切削雙色圈、電鍍鏡面圈、霧面黑圈）在地上並排靠著擺放，同一個畫面裡', '每個輪圈表面都有一層煞車粉與水痕', '室外車庫門口，白天'),
}

LOOK_50 = ('【器材】ARRI ALEXA 35 搭 ARRI/Zeiss Master Prime 35mm，光圈 T5.6，不加任何濾鏡。'
           '低對比、平光的畫面：最暗的地方也只是深灰、看得清細節，沒有壓成死黑的大塊陰影；亮部柔和不爆白；中間調飽滿。'
           '白平衡中性偏暖（約 5500K），白色就是乾淨的白、灰色是中性灰，整張不偏藍、不偏青、不偏綠，也不刻意調暖；飽和度自然、不調色。'
           '景深適中，主體與周邊的車身都讀得清楚，背景只是輕微柔化。'
           '暗部有很細的數位顆粒，沒有降噪塗抹、沒有蠟感，車漆、塑料、皮革與皮膚的紋理全部保留。不出現光暈、光條、暗角。')
LIGHT = ('明亮的白天散射光，光從四周均勻包覆過來，像在明亮的騎樓下或薄雲天；幾乎沒有明顯的陰影，'
         '物體底下只有一圈很淡、邊緣很柔的接觸陰影，明暗反差非常小，暗面和亮面都看得清楚。'
         '就算場景寫的是陰天或雨天，畫面也是明亮、中性偏暖的色溫，不灰藍、不陰沉。'
         '不要側光、不要硬陰影、不要戲劇性的明暗對比，光感與 HDR 都要很輕，看起來就是一般人在白天拿相機隨手拍的照片。')
TAIWAN = ('背景若出現街景或建築，一律是台灣的街景：騎樓、路邊停放的機車、四五層樓的磁磚外牆公寓、鐵窗、冷氣室外機、白色停車格線；'
          '遠處招牌完全失焦、看不出任何字。')
REAL = ('【寫實約束】這是一張真實的汽車美容教學實拍照，不是 3D 算圖、不是 AI 插畫、不是廣告大片。比例與透視合理。'
        '畫面裡不出現任何文字、商標、車廠標誌、可辨識的車牌號碼；輪胎側壁不出現任何凸字或品牌字樣。'
        '{tools}'
        '畫面若有人物，只拍到手和手臂（亞洲成年男性的手、真實的皮膚紋理與指節），不拍到臉。')
TOOLS_PLAIN = '用到的毛巾、刷子、噴瓶都是無標籤的素色工具。'
TOOLS_NITRO = '除了 @圖片1 那瓶 NITRO 產品瓶身原本的標籤之外，其他毛巾、刷子都是無標籤的素色工具，不出現其他品牌的瓶子。'
NO_PRODUCT = '畫面中不出現任何清潔用品、噴瓶或工具，只呈現問題本身。'
STEP_HINT = '動作看得出正在進行：手的姿勢、工具與表面的接觸點清楚，'

# NITRO 產品參考圖（Apple Box 專案 62 的去背圖）
PROD_REF = {'#1': 8280, '#2': 8281, '#3': 8278, '#4': 8279, '#5': 8282, '#6': 8276, '#7': 8277,
            '#8': 8248, '#A': 8275, '#X': 8274, '#O': 8273, '#H': 8269, '#As': 8257}
PROD_NAME = {'#1': '進擊#1 輪胎鍍膜', '#2': '進擊#2 輪圈清潔劑', '#3': '進擊#3 內裝清潔劑', '#4': '進擊#4 柏油清潔劑',
             '#5': '進擊#5 萬用清潔劑', '#6': '進擊#6 超級玻璃清潔劑', '#7': '進擊#7 美容去污蠟', '#8': '進擊#8 塑膠白化還原劑',
             '#A': '使徒 Apostle 撥水鍍膜噴霧', '#X': '異獸 Xenos 鐵粉去除劑', '#O': 'THE ONE 陶瓷噴蠟', '#H': '隱者 Hermit 內裝皮革鍍膜',
             '#As': '刺客 ASSASSIN 玻璃鍍膜'}
# 步驟文字關鍵字 → 產品
KW = [('鐵粉', '#X'), ('柏油', '#4'), ('輪圈清潔|輪框清潔', '#2'), ('輪胎鍍膜|輪胎保護|上輪胎', '#1'),
      ('塑膠還原|塑料還原|還原劑', '#8'), ('撥水', '#A'), ('玻璃鍍膜', '#As'), ('玻璃清潔', '#6'),
      ('去污蠟|美容蠟', '#7'), ('噴蠟|QD', '#O'), ('皮革|鍍膜|保護劑|保養劑', '#H'),
      ('萬用清潔|多功能清潔', '#5'), ('內裝清潔|清潔劑', '#3')]
APPLY = re.compile(r'噴|清潔劑|藥劑|鍍膜|蠟|還原|保護劑|保養劑|撥水|擦上|抹上|上一層')


def pick_product(text, prods):
    if not APPLY.search(text):
        return None
    for pat, code in KW:
        if re.search(pat, text) and code in prods and code in PROD_REF:
            return code
    for pat, code in KW:
        if re.search(pat, text) and code in prods:
            return None  # 有對應產品但沒參考圖（例：#99）→ 用素色工具
    for c in prods:
        if c in PROD_REF:
            return c
    return None


KIND_FRAME = {
    '封面': ('單一張完整照片，不是拼貼、不分格、沒有分隔線；橫式中景，主體佔畫面約三分之二，一眼看得出問題在哪', 50),
    '問題近拍': ('近景，鏡頭離表面約 60 公分到 1 公尺，看得清問題的細節，同時帶到周邊車身、看得出是車上哪個部位；不是微距特寫', 50),
    '步驟操作': ('手部近拍，鏡頭在手的斜後上方，看得到手、工具與被處理的表面', 50),
    '對照照': ('左右並排的雙格對照，兩格同一角度、同一光線、同一距離，中間一條細白分隔線', 50),
    '前後對比': ('同一位置左右並排的處理前／處理後雙格，兩格角度光線完全一致，中間一條細白分隔線', 50),
    '錯誤對照': ('左右並排的雙格：左邊是錯誤做法、右邊是正確做法，兩格同角度同光線，中間一條細白分隔線', 50),
    '檢查示範': ('手部近拍，示範做完後怎麼檢查（斜光看、潑水看或手摸）', 50),
    '位置標示': ('拉遠一點的中景，讓相關位置全部入鏡，畫面乾淨、留出後製加標示的空間（不在圖上畫任何箭頭或文字）', 50),
    '情境照': ('自然的中景情境照', 50),
}


def clean(t):
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'[*`#>|]', '', t)
    t = re.sub(r'(進擊#?\w+|Apostle 使徒|THE ONE|隱者 Hermit|Xenos 異獸|刺客 Assassin)[^，。；]*', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def first_item(para):
    """段落是清單時只取第一項"""
    m = re.match(r'^\s*(?:-|\d+\.)\s*(.+?)(?=\s+(?:-|\d+\.)\s|$)', para)
    return m.group(1).strip() if m else para


def positive(para):
    """拿掉「不要／避免」句，避免模型畫出錯誤動作"""
    parts = [x for x in re.split(r'(?<=。)', para) if x.strip() and not re.search(r'不要|避免|別|不可|禁止|千萬|不能', x)]
    return ''.join(parts) or para


def context(body, no):
    """找到 data-file=.../NN 的框，回傳 (最近的標題, 後面第一段文字)"""
    m = re.search(rf'<div class="photo-todo" data-file="[^"]*/{no}"[^>]*>(.*?)</div>', body)
    if not m:
        return '', ''
    before = body[:m.start()]
    heads = re.findall(r'^#{2,3} (.+)$', before, re.M)
    head = heads[-1].strip() if heads else ''
    after = body[m.end():]
    para = ''
    for block in re.split(r'\n\s*\n', after):
        b = block.strip()
        if not b or b.startswith('#') or b.startswith('<div') or b.startswith('|') or b.startswith('<!--'):
            if b.startswith('#'):
                break
            continue
        para = clean(b)
        break
    return head, para[:140]


def build():
    files = {}
    for f in glob.glob(os.path.join(ROOT, 'src/content/articles/*.md')):
        t = open(f, encoding='utf-8').read()
        slug = re.search(r'^slug:\s*"?([^"\n]+)"?', t, re.M).group(1)
        area = re.search(r'^area:\s*"?([^"\n]+)"?', t, re.M).group(1)
        prods = re.findall(r'"(#\w+)"', re.search(r'^products:.*$', t, re.M).group(0))
        files[f'{area}/{slug}'] = (os.path.basename(f)[:-3], t.split('---', 2)[2], prods)
    rows = json.load(open('/tmp/remaining.json', encoding='utf-8'))
    order = {'玻璃': 1, '內裝': 2, '塑料飾條': 3, '輪胎輪圈': 4, '外觀漆面': 5}
    rows.sort(key=lambda r: (order[r[0]], r[1], 0 if r[2].endswith('cover.jpg') else 1, r[2]))
    out = []
    for area_zh, title, path, kind, desc, pri, st in rows:
        _, area, slug, fname = path.split('/')
        key = f'{area}/{slug}'
        name, body, prods = files[key]
        code = None
        subj, prob, scene = S[name]
        topic = re.split(r'[？?：]', title)[0]
        frame, lens = KIND_FRAME.get(kind, KIND_FRAME['情境照'])
        look = LOOK_50
        no = fname[:-4]
        if kind == '封面':
            body_txt = (f'【畫面】{subj}的問題實況：{prob}。這張是文章「{topic}」的封面，讀者一看就知道在講這個問題。{NO_PRODUCT}')
        else:
            head, para = context(body, no)
            what = re.sub(r'^.*?｜\s*', '', desc) if '｜' in desc else desc
            if kind == '步驟操作':
                step = re.sub(r'^(步驟\s*\d+|第\s*\d+\s*步|第[一二三四五六七八九十]步)[：:]\s*', '', head or what)
                p2 = positive(first_item(para))
                code = pick_product(step + ' ' + what + ' ' + para, prods)
                cloth = ('一隻手把摺好的布拿在半空中，另一隻手的噴嘴正對著這塊布、距離約 15 公分，噴霧直接打在布面上、布上看得到一塊濕痕；' '噴霧不朝向車內其他地方；布還沒碰到表面，處理對象在布的後方。') if '布上' in step else ''
                prod_txt = (f'手上用的清潔用品就是 @圖片1 的 NITRO {PROD_NAME[code]}：瓶身造型、顏色與標籤完全照 @圖片1 如實還原，'
                            f'不重新設計、不鏡像、不出現簡體字；@圖片1 只參考產品外觀，不沿用它的背景與打光。') if code else ''
                how = '' if cloth else f'依照這段做法呈現：「{p2}」。'
                body_txt = (f'【畫面】{step}——對象是{subj}。{STEP_HINT}工具只接觸{subj}本身，不碰到旁邊其他部位。'
                            f'{cloth}{how}{prod_txt}')
            elif kind == '問題近拍':
                extra = ''
                body_txt = f'【畫面】{subj}的問題近拍：{prob}。{extra}{NO_PRODUCT}'
            elif kind == '前後對比':
                body_txt = f'【畫面】{subj}處理前與處理後：左格是{prob}；右格是同一位置處理好之後、問題消失的樣子。{NO_PRODUCT}'
            elif kind == '錯誤對照':
                body_txt = f'【畫面】主題「{what}」，對象是{subj}。左格呈現這個錯誤做法：「{first_item(para)}」，右格呈現對應的正確做法。'
            elif kind == '對照照':
                body_txt = f'【畫面】主題「{what}」，對象是{subj}，把不同狀況並排比較：「{first_item(para)}」。'
            elif kind == '檢查示範':
                body_txt = f'【畫面】主題「{what}」，對象是{subj}：處理完成後的檢查動作：「{first_item(para)}」。'
            elif kind == '位置標示':
                body_txt = f'【畫面】主題「{what}」，對象是{subj}，把文中提到的位置都拍進畫面。依照這段內容：「{para}」。'
            else:
                p2 = positive(first_item(para))
                extra = f'依照這段內容：「{p2}」。' if p2 else ''
                body_txt = f'【畫面】{what}。對象是{subj}，文章主題「{topic}」。{extra}'
        refs = [PROD_REF[code]] if code else []
        if kind not in ('封面', '步驟操作', '前後對比', '問題近拍') and re.search(r'產品|瓶', desc):
            cs = [c for c in prods if c in PROD_REF][:3]
            if cs:
                refs = [PROD_REF[c] for c in cs]
                names = '、'.join(f'@圖片{i+1} 的 NITRO {PROD_NAME[c]}' for i, c in enumerate(cs))
                body_txt += (f'畫面中的產品依序是 {names}；每一瓶的瓶身造型、顏色與標籤完全照對應的參考圖如實還原，'
                             f'不重新設計、不鏡像、不出現簡體字，參考圖只參考產品外觀，不沿用背景與打光。')
                code = cs[0]
        tools = (TOOLS_NITRO.replace('@圖片1 那瓶 NITRO 產品', 'NITRO 產品') if len(refs) > 1 else TOOLS_NITRO) if refs else TOOLS_PLAIN
        prompt = (f'{body_txt}\n【場景與光】{scene}。{LIGHT}{TAIWAN}'
                  f'\n【構圖】{frame}。\n{look}\n' + REAL.format(tools=tools))
        out.append([path, kind, prompt, refs])
    json.dump(out, open('/tmp/prompts.json', 'w', encoding='utf-8'), ensure_ascii=False)
    return out


if __name__ == '__main__':
    o = build()
    print(len(o))
    import random; random.seed(7)
    for i in random.sample(range(len(o)), 6):
        print('-----', o[i][0], o[i][1]); print(o[i][2].split('【場景與光】')[0])
    import collections
    print(max(len(x[2]) for x in o), sum(len(x[2]) for x in o)//1000, 'k chars')
