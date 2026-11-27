"""v4 提示詞（精簡版＋第一批 50 張自檢後的修正）。
修正點（2026-11-21 自檢）：
1. 不需要人的畫面（封面／問題近拍／前後對比／對照照／位置標示）明寫「沒有任何人、沒有手」；
   需要手的畫面只准操作者兩隻手從鏡頭這側伸入，車內不得有其他人或身體部位。
2. 輪圈／輪胎一律裝在車上、套著完整輪胎、帶到葉子板（不准空輪圈、不准擺在桌上或別台車上）。
3. 零件都裝好在正確位置：引擎蓋關著、無拆下或浮空零件、方向盤與座椅結構正確（場景寫明打開的除外）。
4. 背景店面沒有招牌、牆上沒有任何字。
5. 問題近拍跟封面拉開：更近的局部、斜 45 度、背景以車身為主。
6. 問題要明顯，一眼看得出來；工具只在步驟／檢查類出現。
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prompts as M

# 封面主體修正（自檢失敗的那幾篇）
S_FIX = {
 'glass-coating-haze': ('轎車擋風玻璃（從車外、站在引擎蓋前方斜看玻璃表面）', '玻璃外側表面殘留沒擦乾淨的鍍膜液，一塊塊白霧與彩虹色油影浮在玻璃表面上，看得出是在玻璃外面、不是在車裡', '有遮蔭的室外車位，白天'),
 'interior-pet-hair': ('汽車後座的灰色布面椅墊', '椅面上卡滿一片淺色短狗毛，還有幾個小小的泥巴狗腳掌印（一個肉墊加四個小圓點的形狀，不是鞋印）', '車內後座，車門打開，白天'),
 'interior-suede-alcantara': ('黑色麂皮（Alcantara）跑車座椅的椅面與側翼', '常坐的椅面與側翼絨毛被壓扁、發亮、顏色變深，跟旁邊沒磨到、霧面的絨毛對比明顯', '車內，車門打開，白天'),
 'trim-wax-on-trim': ('車門下方的黑色未烤漆塑料護板與上方烤漆車身的交界', '黑色塑料表面的細紋路裡卡著乾掉的白色蠟漬，沿著烤漆邊緣形成一條條白痕；烤漆車身本身乾淨、沒有刮痕', '室外有遮蔭的車位'),
 'trim-new-car-trim-care': ('一台白色新車的車頭一角：前保險桿下緣與輪拱的黑色未烤漆塑料飾條', '黑色塑料飾條深黑、完整沒有白化，跟白色烤漆車身對比清楚', '室外，晴天'),
 'trim-rubber-seals': ('車門打開後，裝在車門框邊緣的黑色橡膠密封條', '膠條灰白、變乾、表面粗糙，溝槽卡著細沙', '車門打開，白天'),
 'trim-wheel-arch-mud': ('前輪輪拱內側與葉子板下緣的黑色塑料（輪胎裝在車上，從輪胎上方看進輪拱）', '輪拱內襯卡滿乾掉的泥巴與泥沙，變成灰白色一片', '室外，雨後'),
 'trim-wiper-cowl-mirror': ('擋風玻璃下方的黑色雨刷蓋板（引擎蓋關著）', '黑色塑料曬到灰白，格柵縫裡卡著樹葉與灰塵', '室外，晴天'),
 'trim-chrome-trim': ('轎車側面車窗下緣那一條細長的亮銀色電鍍鍍鉻飾條（車身側面中景，整條飾條清楚入鏡）', '原本像鏡面的飾條變得霧霧的，上面有一點一點白色水痕', '室外，陰天'),
 'wheels-wheel-brush': ('裝在車上的五輻銀色鋁合金輪圈', '輪輻縫隙與輪圈內側卡滿黑灰色煞車粉，越深處越髒', '室外，白天'),
 'wheels-wheel-cleaning-frequency': ('一台銀色轎車的正側面，同一台車的前輪與後輪同時入鏡', '前輪輪圈明顯比後輪黑，覆蓋一層黑灰色煞車粉，後輪相對乾淨', '室外，白天'),
 'wheels-brake-dust': ('裝在車上的五輻銀色鋁合金輪圈', '輪圈表面與輪輻內側覆蓋一層黑灰色煞車粉', '室外，白天'),
 'wheels-tire-coating-how-often': ('裝在車上的汽車輪胎側壁', '輪胎側壁顏色變灰、一塊深一塊淺', '室外，白天'),
 'wheels-iron-fallout-color': ('裝在車上的銀色鋁合金輪圈', '輪圈表面有褐色小點，表面正流下一道道紫紅色液體', '室外，陰天'),
 'paint-iron-fallout': ('白色轎車的車尾下緣與後保險桿（整台車的車尾入鏡、保險桿裝在車上）', '白色車漆上一點一點細小的橘色、咖啡色鐵鏽點', '室外，陰天'),
 'interior-fabric-seat-stains': ('灰色布面汽車座椅（座椅上沒有人）', '椅面上有咖啡色汙漬與一圈深色水痕邊緣', '車內，車門打開，白天'),
 'glass-water-spots': ('轎車擋風玻璃與側窗', '玻璃上一點一點白色水垢圓斑，乾掉後清楚可見', '室外，晴天'),
}
S = dict(M.S); S.update(S_FIX)

NOHUMAN = '沒有任何人，沒有手或身體。'
HANDS = '只有操作者兩隻手與前臂（亞洲成年男性）從畫面正下方伸入，不從左右兩側或上方進來，前臂裸露、看不到袖子或腳；鏡頭就是操作者自己的視線（第一人稱），畫面四個邊都不能出現任何人的頭、頭髮、臉、肩膀、衣服下擺或軀幹，車內外與街上也沒有其他人。'
INTACT = '零件都裝好在正確位置，輪圈裝在車上且有輪胎，沒有拆下、浮空、變形的零件；引擎蓋與車門關著（場景寫打開的除外）。'
EXTERIOR = '鏡頭在車外、操作者站在車外，畫面下方看得到引擎蓋或車身外板；看不到儀表板、方向盤、座椅或任何車內內裝。'
WHEEL = '輪圈裝在車上、外面套著完整輪胎，畫面帶到葉子板，輪圈中心蓋素面無標誌。'

TAIL = ('【光】白天散射光，低反差、幾乎無陰影，約 5500K 中性偏暖、不偏藍，陰雨天也明亮；HDR 很輕，像白天隨手拍。'
        '街景一律台灣（騎樓、機車、磁磚公寓、鐵窗、冷氣機），店面無招牌、牆上無任何字，馬路上方沒有門架、指示牌或看板。\n'
        '【構圖】{frame}\n'
        '【器材】ALEXA 35＋Master Prime 35mm，T5.6，無濾鏡；低對比平光、最暗只到深灰；色彩自然；景深適中；細顆粒、無蠟感；無光暈暗角。\n'
        '【約束】真實汽車美容實拍，不是 3D、不是插畫；無任何文字、商標、車標、車牌、輪胎凸字；畫面上不加任何字幕、標題、說明字或「錯誤／正確」之類的文字標籤；{tools}{people}{intact}')

FRAME = {
 '封面': '單張完整照片，不拼貼、不分格；橫式中景，主體約佔三分之二，問題明顯、一眼看得出來。',
 '問題近拍': '比封面更靠近的局部：從斜 45 度側面拍，只看問題最明顯的那一塊（約一張 A4 紙大小的範圍），背景以車身本身為主、只露一點點街景；離表面約 50 到 80 公分，不是微距特寫。',
 '步驟操作': '手部近拍，鏡頭在手的斜後上方，看得到手、工具與被處理的表面，動作正在進行。',
 '對照照': '左右並排的雙格對照，兩格同一角度、同一光線、同一距離，中間一條細白分隔線。',
 '前後對比': '同一位置左右並排的處理前／處理後雙格，兩格角度光線完全一致，中間一條細白分隔線。',
 '錯誤對照': '左右並排的雙格（左邊是錯誤做法的結果、右邊是正確做法的結果，只靠畫面本身看出差別，不寫字），兩格同角度同光線，中間一條細白分隔線；兩格的差別必須非常大，縮成手機尺寸也一眼看得出來，髒的那一格要明顯誇張。',
 '檢查示範': '手部近拍，示範做完後怎麼檢查（斜看反光、潑水看或手摸），被檢查的表面清楚。',
 '位置標示': '拉遠一點的中景，相關位置全部入鏡，畫面乾淨、留出後製加標示的空間（圖上不畫箭頭或文字）。',
 '情境照': '自然的中景情境照，單張完整照片，不拼貼。',
}
NO_HUMAN_KINDS = {'封面', '問題近拍', '前後對比', '對照照', '位置標示'}
HAND_WORDS = re.compile(r'手|擦|噴|刷|抹|拿|按|摸|倒|沖|洗|拉|撕|吸|貼')


def build(rows):
    files = {}
    import glob
    for f in glob.glob(os.path.join(M.ROOT, 'src/content/articles/*.md')):
        t = open(f, encoding='utf-8').read()
        slug = re.search(r'^slug:\s*"?([^"\n]+)"?', t, re.M).group(1)
        area = re.search(r'^area:\s*"?([^"\n]+)"?', t, re.M).group(1)
        prods = re.findall(r'"(#\w+)"', re.search(r'^products:.*$', t, re.M).group(0))
        files[f'{area}/{slug}'] = (os.path.basename(f)[:-3], t.split('---', 2)[2], prods)
    out = []
    for title, path, kind, desc in rows:
        _, area, slug, fname = path.split('/')
        name, body, prods = files[f'{area}/{slug}']
        subj, prob, scene = S[name]
        topic = re.split(r'[？?：]', title)[0]
        no = fname[:-4]
        code, refs = None, []
        head, para = ('', '') if kind == '封面' else M.context(body, no)
        what = re.sub(r'^.*?｜\s*', '', desc) if '｜' in desc else desc
        if kind == '封面':
            txt = f'{subj}的問題實況：{prob}。文章「{topic}」的封面。畫面中不出現任何清潔用品或工具，只呈現問題本身。'
        elif kind == '問題近拍':
            txt = f'{subj}的問題局部近看：{prob}。這張配文章段落「{what}」。畫面中不出現任何清潔用品或工具，只呈現問題本身。'
        elif kind == '步驟操作':
            step = re.sub(r'^(步驟\s*\d+|第\s*\d+\s*步|第[一二三四五六七八九十]步)[：:]\s*', '', head or what)
            p2 = M.positive(M.first_item(para))
            code = M.pick_product(step + ' ' + what + ' ' + para, prods)
            spray = re.search(r'噴', step + p2)
            cloth = '布上' in step
            if cloth:
                act = ('一隻手把摺好的布拿在半空中，另一隻手拿著噴瓶、噴嘴正對著這塊布、距離約 15 公分，看得到一道細霧從噴嘴打在布面上、布上有一塊濕痕；'
                       '布還沒碰到表面，處理對象在布的後方。')
            elif spray:
                act = f'看得到一道細霧從噴嘴噴出、正落在{subj}上，表面有剛噴上的細小水點。依照這段做法：「{p2}」。'
            else:
                act = f'依照這段做法：「{p2}」。'
            txt = f'{step}——對象是{subj}。工具只接觸{subj}本身。{act}'
            if code:
                refs = [M.PROD_REF[code]]
                txt += (f'手上的清潔用品就是 @圖片1 的 NITRO {M.PROD_NAME[code]}：瓶身造型、顏色與標籤照 @圖片1 如實還原，不重新設計、不鏡像；'
                        f'@圖片1 只參考產品外觀，不沿用它的背景與打光。')
        elif kind == '前後對比':
            txt = f'{subj}處理前與處理後：左格是{prob}；右格是同一位置處理好之後、問題消失的樣子。畫面中不出現任何清潔用品或工具。'
        elif kind == '錯誤對照':
            txt = f'主題「{what}」，對象是{subj}。左格呈現這個錯誤做法：「{M.first_item(para)}」，右格呈現對應的正確做法。'
        elif kind == '對照照':
            txt = f'主題「{what}」，對象是{subj}，把不同狀況並排比較：「{M.first_item(para)}」。'
        elif kind == '檢查示範':
            txt = f'主題「{what}」，對象是{subj}：處理完成後的檢查動作：「{M.first_item(para)}」。'
        elif kind == '位置標示':
            txt = f'主題「{what}」，對象是{subj}，把文中提到的位置都拍進畫面：「{para}」。'
        else:
            p2 = M.positive(M.first_item(para))
            txt = f'{what}。對象是{subj}，文章主題「{topic}」。' + (f'依照這段內容：「{p2}」。' if p2 else '')
        if kind not in ('封面', '步驟操作', '前後對比', '問題近拍') and re.search(r'產品|瓶', desc):
            cs = [c for c in prods if c in M.PROD_REF][:3]
            if cs:
                refs = [M.PROD_REF[c] for c in cs]
                names = '、'.join(f'@圖片{i+1} 的 NITRO {M.PROD_NAME[c]}' for i, c in enumerate(cs))
                txt += f'畫面中的產品依序是 {names}；每一瓶照對應參考圖如實還原，不重新設計、不鏡像，參考圖只參考產品外觀。'
        if re.search(r'輪圈', subj) and name != 'wheels-wheel-types-care':
            txt += WHEEL
        if kind in NO_HUMAN_KINDS:
            people = NOHUMAN
        elif kind in ('步驟操作', '檢查示範', '錯誤對照') or HAND_WORDS.search(txt):
            people = HANDS
        else:
            people = NOHUMAN
        tools = ('除了 NITRO 產品原本的標籤，其他毛巾、刷子都是素色無標籤，不出現其他品牌的瓶子。' if refs
                 else ('工具一律素色無標籤。' if people == HANDS else ''))
        prompt = (f'【畫面】{txt}\n【場景】{scene}。\n' +
                  TAIL.format(frame=FRAME.get(kind, FRAME['情境照']), tools=tools, people=people, intact=INTACT))
        out.append([path, kind, prompt, refs])
    return out


if __name__ == '__main__':
    import csv
    rows = list(csv.reader(open('/home/claude/out/prompts_v3.csv', encoding='utf-8-sig')))[1:]
    allr = [[r[2], r[8], r[3], r[4]] for r in rows]
    o = build(allr)
    json.dump(o, open('/tmp/prompts_v4.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(o), max(len(x[2]) for x in o))
