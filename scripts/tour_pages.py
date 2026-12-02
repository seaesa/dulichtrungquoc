"""Trang chi tiết cho các gói trong "Tour gợi ý" (option_tours.TOURS).

Lịch trình, hạng mục bao gồm/không bao gồm viết lại theo thông tin tour tương ứng trên Klook (xem ngày 2026-12-02),
chỉ mang tính tham khảo. Mọi chữ là cặp (ja, en). Giá và thời lượng trên thẻ lấy từ option_tours.TOURS.
"""
import i18n_en
import option_tours

INFO = ('基本情報', 'At a glance')
HL = ('ツアーの見どころ', 'Tour highlights')
PLAN = ('行程の目安', 'Sample itinerary')
INC = ('料金に含まれるもの（目安）', 'Usually included')
EXC = ('料金に含まれないもの', 'Not included')
TIPS = ('ご参加前のご確認', 'Before you go')
NOTE = ('行程・料金に含まれる内容は参考情報です。天候や交通状況で変わることがあります。ご予約の際に最新の内容をご確認ください。',
        'The itinerary and inclusions are for reference and may change with weather or traffic. Please confirm the latest details when you book.')
L_TIME, L_START, L_PRICE = ('所要時間', 'Duration'), ('出発・営業時間', 'Departure / hours'), ('参考料金', 'Guide price')

# slug, thư mục ảnh gallery, lead, thời lượng, giờ, điểm nổi bật, lịch trình [(giờ, việc)], bao gồm, không bao gồm, lưu ý
T = [
 dict(slug='tour-ba-na-hills-1-ngay', gallery='cau-vang',
  lead=('ダナン発の日帰りで、ロープウェイ、ゴールデンブリッジ、フランス村をまとめて楽しむツアーです。', 'A day trip from Da Nang covering the cable car, the Golden Bridge and the French Village.'),
  dur=('約8時間30分〜9時間', 'About 8.5–9 hours'), start=('朝7:30または9:30出発', 'Departs 07:30 or 09:30'),
  hl=[('世界有数の長さと高さを誇るロープウェイで山頂へ', 'Ride one of the world’s longest and highest cable cars'),
      ('巨大な手に支えられたゴールデンブリッジを散策', 'Walk the Golden Bridge held up by giant stone hands'),
      ('フランス村と花園、屋内遊園地ファンタジーパーク', 'French Village, flower gardens and the indoor Fantasy Park')],
  plan=[(('朝', 'Morning'), ('ダナン市内のホテルまたは集合場所を出発', 'Leave from your Da Nang hotel or the meeting point')),
        (('到着後', 'On arrival'), ('スオイモー駅からロープウェイで山上へ', 'Cable car up from Suoi Mo station')),
        (('午前の後半', 'Late morning'), ('ゴールデンブリッジ、ル・ジャルダン・ダムール花園', 'Golden Bridge and Le Jardin d’Amour gardens')),
        (('日中', 'Midday'), ('フランス村、ルナ城、ファンタジーパーク', 'French Village, Luna Castle and Fantasy Park')),
        (('16:30頃', 'About 16:30'), ('下山してダナンへ戻ります', 'Head back down and return to Da Nang'))],
  inc=[('往復の送迎（対象エリア内）', 'Round-trip transfers within the pick-up area'),
       ('バーナーヒルズ入場とロープウェイ', 'Ba Na Hills admission and cable car'),
       ('英語・ベトナム語ガイド', 'English / Vietnamese-speaking guide')],
  exc=[('昼食（ビュッフェは追加で手配できます）', 'Lunch (a buffet can be added)'),
       ('蝋人形館、ワインセラー、アルパインコースター', 'Wax museum, wine cellar and Alpine Coaster'),
       ('チップなど個人的な費用、祝日の追加料金', 'Tips, personal expenses and holiday surcharges')],
  tips=[('山の上は涼しいので薄手の上着と歩きやすい靴をご用意ください。', 'It is cool on the mountain, so bring a light jacket and comfortable shoes.'),
        ('身長99cm以下のお子様は無料、100〜139cmは子供料金、140cm以上は大人料金が目安です。', 'As a guide, children up to 99 cm go free, 100–139 cm pay the child rate and 140 cm or more pay the adult rate.')]),
 dict(slug='ve-sun-world-ba-na-hills', gallery='ba-na-hills',
  lead=('送迎やガイドは不要で、ご自分のペースでバーナーヒルズを回りたい方向けの入場券です。', 'An admission ticket for visitors who want to explore Ba Na Hills at their own pace, without a transfer or guide.'),
  dur=('自由見学（目安5〜8時間）', 'Self-guided, usually 5–8 hours'), start=('ご希望日に利用', 'Use on your chosen date'),
  hl=[('緑の森と丘を越えるロープウェイ', 'Cable car over forests and hills'),
      ('ゴールデンブリッジとフランス村', 'The Golden Bridge and the French Village'),
      ('ファンタジーパークのゲームや乗り物', 'Games and rides at Fantasy Park')],
  plan=[(('早朝', 'Early'), ('混雑前に到着し、まずゴールデンブリッジへ', 'Arrive early and see the Golden Bridge first')),
        (('午前', 'Morning'), ('花園とワインセラー周辺を散策', 'Stroll the gardens and the wine cellar area')),
        (('昼', 'Lunch'), ('フランス村で食事と写真撮影', 'Eat and take photos in the French Village')),
        (('午後', 'Afternoon'), ('ファンタジーパーク、巨大仏像などを見学', 'Fantasy Park, the large Buddha statue and more'))],
  inc=[('サンワールド バーナーヒルズ入場券', 'Sun World Ba Na Hills admission'),
       ('往復ロープウェイ', 'Round-trip cable car')],
  exc=[('ホテル送迎とガイド', 'Hotel transfers and guide'),
       ('食事、アルパインコースター、優先パスなどの追加オプション', 'Meals, Alpine Coaster, priority pass and other add-ons')],
  tips=[('午後は涼しく、雨が降ることもあります。上着と雨具があると安心です。', 'Afternoons can turn cool and rainy, so a jacket and rain gear help.'),
        ('昼食付きや送迎付きのセットもご相談いただけます。', 'Ask us about packages with lunch or transport.')]),
 dict(slug='tour-my-son-nua-ngay', gallery='my-son',
  lead=('世界遺産のミーソン遺跡で、チャンパ王国の祠堂群を半日で巡ります。', 'A half-day visit to the Champa temple towers of the My Son UNESCO World Heritage Site.'),
  dur=('約5〜6時間', 'About 5–6 hours'), start=('午前または午後（午後は13:00頃出発）', 'Morning or afternoon (afternoon leaves about 13:00)'),
  hl=[('ジャングルに囲まれたチャンパの遺跡群', 'Champa ruins surrounded by jungle'),
      ('ヒンドゥーの神々の石彫と煉瓦の塔', 'Stone carvings of Hindu deities and brick towers'),
      ('現地でチャンパ舞踊を鑑賞', 'A Champa dance performance on site')],
  plan=[(('13:00頃', 'About 13:00'), ('ダナン市内を出発（午後便の場合）', 'Leave Da Nang (afternoon departure)')),
        (('14:30頃', 'About 14:30'), ('ミーソン遺跡に到着、約2時間半の見学と舞踊鑑賞', 'Arrive at My Son for about 2.5 hours, including the dance show')),
        (('18:00〜19:00頃', 'About 18:00–19:00'), ('ダナンへ戻ります', 'Return to Da Nang'))],
  inc=[('往復の送迎（対象エリア内）', 'Round-trip transfers within the pick-up area'),
       ('英語ガイド', 'English-speaking guide'),
       ('地元食堂のミークアン（麺料理）', 'Mi Quang noodles at a local eatery')],
  exc=[('ミーソン遺跡の入場料（1名 約150,000VND、現地払い）', 'My Son entrance fee (about 150,000 VND per person, paid on site)'),
       ('チップ、祝日の追加料金', 'Tips and holiday surcharges')],
  tips=[('雨の日は雨具をご用意ください。肩と膝が隠れる服装がおすすめです。', 'Bring rain gear on wet days. Clothes covering shoulders and knees are recommended.'),
        ('食事の制限がある方は予約時にお知らせください。', 'Tell us about dietary needs when you book.')]),
 dict(slug='thuyen-song-hoai-hoi-an', gallery='hoi-an',
  lead=('灯りがともるホイアン旧市街を眺めながら、小舟に乗って灯籠を流します。', 'Take a small boat past the lantern-lit Old Town and release a floating lantern.'),
  dur=('乗船は約10〜15分', 'About 10–15 minutes on the water'), start=('毎日17:00〜21:30（最終受付21:00頃）', 'Daily 17:00–21:30 (last entry about 21:00)'),
  hl=[('夜のホイ川から旧市街の灯りを鑑賞', 'See the Old Town lights from the Hoai River'),
      ('願いを込めて灯籠流し', 'Make a wish and float a lantern'),
      ('乗船後はナイトマーケットの散策も', 'Explore the night market afterwards')],
  plan=[(('集合', 'Meet'), ('旧市街の乗り場へ（開始10分前まで）', 'Come to the Old Town pier 10 minutes early')),
        (('乗船', 'Boat'), ('最大5名の小舟で遊覧し、灯籠を流します', 'Cruise in a boat for up to 5 people and release your lantern')),
        (('下船後', 'Afterwards'), ('旧市街とナイトマーケットを自由散策', 'Free time in the Old Town and night market'))],
  inc=[('小舟の乗船券（約10〜15分）', 'Boat ticket (about 10–15 minutes)'),
       ('灯籠（1名につき1つ）', 'One lantern per person'),
       ('ハーブティー（1名につき1杯）', 'One herbal tea per person')],
  exc=[('ホイアン旧市街の入場券', 'Hoi An Ancient Town ticket'),
       ('ホテル送迎', 'Hotel transfers'),
       ('チップ、祝日の追加料金', 'Tips and holiday surcharges')],
  tips=[('車椅子でのご利用はできません。飲酒されている場合は乗船をお断りすることがあります。', 'Not wheelchair accessible. Boarding may be refused to anyone who is intoxicated.')]),
 dict(slug='tour-rieng-da-nang-hoi-an', gallery='ngu-hanh-son',
  lead=('専用車とガイドで、五行山、ココナッツ林のかご舟、ホイアン旧市街を一日で巡ります。', 'A private car and guide take you to the Marble Mountains, a coconut-forest basket boat and Hoi An Old Town in one day.'),
  dur=('約7〜8時間', 'About 7–8 hours'), start=('出発時間は相談（午後出発もおすすめ）', 'Start time on request; an afternoon start works well'),
  hl=[('五行山の洞窟と寺院、麓の石彫り村', 'Caves and pagodas of the Marble Mountains and the stone-carving village'),
      ('バイマウのココナッツ林でかご舟体験', 'Basket boat ride in the Bay Mau coconut forest'),
      ('夕暮れから夜のホイアン旧市街', 'Hoi An Old Town from dusk into the evening')],
  plan=[(('出発', 'Start'), ('ダナンのホテルでお迎え', 'Pick-up at your Da Nang hotel')),
        (('約1時間15分', 'About 75 min'), ('五行山を見学し、ノンヌオック石彫り村へ', 'Marble Mountains, then Non Nuoc stone village')),
        (('約1時間15分', 'About 75 min'), ('バイマウのココナッツ林でかご舟', 'Basket boat in the Bay Mau coconut forest')),
        (('夕方', 'Evening'), ('夕食後、ホイアン旧市街を散策', 'Dinner, then a walk around Hoi An Old Town')),
        (('夜', 'Night'), ('ナイトマーケットに立ち寄り、ホテルへ', 'Night market stop and return to your hotel'))],
  inc=[('専用車とガイド', 'Private vehicle and guide'),
       ('五行山、ココナッツ林、ホイアン旧市街の入場', 'Entry to Marble Mountains, coconut forest and Hoi An Old Town'),
       ('ベトナム料理の夕食', 'Vietnamese dinner')],
  exc=[('ホイ川のボートと灯籠流し', 'Hoai River boat and lantern release'),
       ('五行山のエレベーター（片道 約15,000VND）、電気自動車', 'Marble Mountains lift (about 15,000 VND one way) and electric buggy'),
       ('飲み物、チップ、祝日の追加料金', 'Drinks, tips and holiday surcharges')],
  tips=[('階段と徒歩が多いコースです。歩きやすい靴と雨具をご用意ください。', 'There are many steps and a lot of walking, so bring good shoes and rain gear.')]),
 dict(slug='tour-hue-tu-da-nang', gallery='lang-khai-dinh',
  lead=('ハイヴァン峠を越えて古都フエへ。王宮、カイディン帝廟、ティエンムー寺を日帰りで巡ります。', 'Cross the Hai Van Pass to Hue and see the Imperial City, Khai Dinh Tomb and Thien Mu Pagoda in a day.'),
  dur=('約10時間30分', 'About 10.5 hours'), start=('7:30〜8:00出発、17:30〜18:00帰着', 'Leaves 07:30–08:00, back 17:30–18:00'),
  hl=[('ハイヴァン峠とラップアン湖の絶景', 'Views over the Hai Van Pass and Lap An Lagoon'),
      ('東西の様式が融合したカイディン帝廟', 'Khai Dinh Tomb, a blend of Eastern and Western styles'),
      ('阮朝の王宮とフォン川沿いのティエンムー寺', 'The Nguyen dynasty citadel and Thien Mu Pagoda on the Perfume River')],
  plan=[(('7:30〜8:00', '07:30–08:00'), ('ダナン市内でお迎え', 'Pick-up in Da Nang')),
        (('約1時間', 'About 1 hour'), ('ハイヴァン峠、ラップアン湖', 'Hai Van Pass and Lap An Lagoon')),
        (('約1時間30分', 'About 90 min'), ('カイディン帝廟', 'Khai Dinh Tomb')),
        (('約1時間', 'About 1 hour'), ('フエ王宮', 'Hue Imperial City')),
        (('約1時間', 'About 1 hour'), ('ティエンムー寺とフォン川', 'Thien Mu Pagoda and the Perfume River')),
        (('17:30〜18:00', '17:30–18:00'), ('ダナンに帰着', 'Back in Da Nang'))],
  inc=[('往復の送迎（対象エリア内）', 'Round-trip transfers within the pick-up area'),
       ('英語・ベトナム語ガイド', 'English / Vietnamese-speaking guide'),
       ('王宮とカイディン帝廟の入場料', 'Imperial City and Khai Dinh Tomb tickets')],
  exc=[('昼食と飲み物（追加できる場合があります）', 'Lunch and drinks (may be added)'),
       ('保険、チップ、祝日の追加料金', 'Insurance, tips and holiday surcharges')],
  tips=[('移動時間が長いコースです（ダナン〜フエは片道約2時間半）。', 'This is a long day: Da Nang to Hue takes about 2.5 hours each way.'),
        ('王宮や寺院では肩と膝が隠れる服装でお願いします。', 'Cover shoulders and knees at the citadel and pagoda.')]),
 dict(slug='tour-hue-tau-di-san', gallery='dai-noi',
  lead=('行きは観光列車で海沿いの景色を楽しみ、フエの王宮、寺院、帝廟を巡る日帰りツアーです。', 'Ride the heritage train along the coast, then visit the Hue citadel, pagoda and royal tomb.'),
  dur=('約11時間30分', 'About 11.5 hours'), start=('6:30出発、18:00頃帰着', 'Leaves 06:30, back about 18:00'),
  hl=[('ダナン湾とランコーを望む列車の旅', 'A train journey with views of Da Nang Bay and Lang Co'),
      ('フエ王宮とティエンムー寺、カイディン帝廟', 'Hue Imperial City, Thien Mu Pagoda and Khai Dinh Tomb'),
      ('フエ料理の昼食', 'A Hue-style lunch')],
  plan=[(('6:30', '06:30'), ('ダナン中心部でお迎え', 'Pick-up in central Da Nang')),
        (('朝', 'Morning'), ('ダナン駅から観光列車に乗車、ランコー駅へ', 'Heritage train from Da Nang station via Lang Co')),
        (('約1時間30分', 'About 90 min'), ('フエ王宮を見学', 'Hue Imperial City')),
        (('昼', 'Lunch'), ('地元レストランで昼食', 'Lunch at a local restaurant')),
        (('午後', 'Afternoon'), ('ティエンムー寺、カイディン帝廟', 'Thien Mu Pagoda and Khai Dinh Tomb')),
        (('18:00頃', 'About 18:00'), ('車でダナンへ帰着', 'Return to Da Nang by road'))],
  inc=[('観光列車の乗車券', 'Heritage train ticket'),
       ('専用バンでの移動と英語ガイド', 'Van transfers and English-speaking guide'),
       ('昼食と見学先の入場料', 'Lunch and entrance tickets')],
  exc=[('保険、宿泊、チップなど個人的な費用', 'Insurance, accommodation, tips and personal expenses'),
       ('車内での飲食', 'Food and drinks on the train')],
  tips=[('列車の時刻や座席は運行状況により変わることがあります。早めのご予約をおすすめします。', 'Train times and seats depend on operations, so book early.')]),
]

PAGES = {}
for tour, t in zip(option_tours.TOURS, T):
    tour['slug'] = t['slug']
    vi, ja, _ko = tour['title']
    price = f"${tour['price']}"
    price_ja = price + ('〜' if tour.get('from_') else '') + ' / 1名'
    price_en = ('From ' if tour.get('from_') else '') + price + ' per person'
    pr = (price_ja, price_en)
    steps = [(a, b) for a, b in t['plan']]
    pairs = [t['lead'], INFO, HL, PLAN, INC, EXC, TIPS, NOTE, L_TIME, L_START, L_PRICE, t['dur'], t['start'], pr,
             *t['hl'], *t['inc'], *t['exc'], *t['tips'], *[x for s in steps for x in s]]
    for j, en in pairs:
        if i18n_en.PAGES_EN.get(j, en) != en:
            raise ValueError(f'Trùng khoá tiếng Nhật, khác bản tiếng Anh: {j[:30]}')
        i18n_en.PAGES_EN[j] = en
    p = lambda x: (x[0], x[0])  # cặp (ja, ko); tiếng Hàn không còn xuất
    PAGES[t['slug']] = dict(
        title=vi, img=tour['img'], lead=p(t['lead']),
        blocks=[('place_img', tour['img'], t['gallery']),
                ('h', p(INFO)), ('cards', [('fa-clock', p(L_TIME), p(t['dur'])), ('fa-calendar-day', p(L_START), p(t['start'])), ('fa-tag', p(L_PRICE), p(pr))]),
                ('book',),
                ('h', p(HL)), ('ul', [p(x) for x in t['hl']]),
                ('h', p(PLAN)), ('steps', [(p(a), p(b)) for a, b in steps]),
                ('h', p(INC)), ('ul', [p(x) for x in t['inc']]),
                ('h', p(EXC)), ('ul', [p(x) for x in t['exc']]),
                ('h', p(TIPS)), ('ul', [p(x) for x in t['tips']]),
                ('note', p(NOTE)), ('book',)])
