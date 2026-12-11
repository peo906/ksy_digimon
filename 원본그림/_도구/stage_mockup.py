"""단계별 기본 자세 목업: 게임과 같은 화면 크기(SCALE x 단계 배율)로 한 줄씩 세움"""
import sys, runpy, glob, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '.'); sys.argv = ['x']
m = runpy.run_path('pet.pyw', run_name='pet'); g = m['g']
SCALE, FIT = m['SCALE'], m['STAGE_FIT']
font = ImageFont.truetype('malgun.ttf', 13); bold = ImageFont.truetype('malgunbd.ttf', 15)

def fit_scale(im, stage):
    b = im.getbbox(); f = FIT.get(stage)
    return max(1.0, f / ((b[3] - b[1]) * 48 / max(48, im.height))) if f else 1.0   # 키는 48칸 기준

rows = {}
for sp, v in g.SPECIES.items():
    im = m['pil'](m['frame_id'](sp, 0)); rows.setdefault(v['stage'], []).append((v['name'], im, m['sp_size'](sp), False))
NEW = {'punimon': ('푸니몬(새)', g.BABY1), 'poyomon': ('포요몬', g.BABY1), 'botamon': ('깜몬(새)', g.BABY1), 'yukimibotamon': ('하얀몬', g.BABY1), 'pichimon': ('피치몬', g.BABY1), 'nyokimon': ('새싹몬', g.BABY1), 'bubbmon': ('뽀글몬', g.BABY1), 'yuramon': ('유라몬', g.BABY1), 'tsunomon': ('뿔몬', g.BABY2), 'tokomon': ('토코몬', g.BABY2), 'nyaromon': ('야옹몬', g.BABY2), 'pukamon': ('둥실몬', g.BABY2), 'pyocomon': ('어니몬', g.BABY2), 'mochimon': ('모티몬', g.BABY2), 'tanemon': ('시드몬', g.BABY2), 'koromon': ('코로몬(새)', g.BABY2), 'gabumon': ('파피몬', g.ROOKIE), 'agumon': ('아구몬(새)', g.ROOKIE), 'patamon': ('파닥몬', g.ROOKIE), 'elecmon': ('에렉몬', g.ROOKIE), 'gomamon': ('쉬라몬', g.ROOKIE), 'plotmon': ('플롯트몬', g.ROOKIE), 'piyomon': ('피요몬', g.ROOKIE), 'tentomon': ('텐타몬', g.ROOKIE), 'palmon': ('팔몬', g.ROOKIE), 'garurumon': ('가루몬', g.CHAMP), 'tailmon': ('가트몬', g.CHAMP), 'angemon': ('엔젤몬', g.CHAMP), 'devimon': ('데블몬(새)', g.CHAMP), 'weregarurumon': ('워가루몬', g.ULT), 'monochromon': ('모노크로몬', g.CHAMP), 'tuskmon': ('터스크몬', g.CHAMP), 'coelamon': ('시라몬', g.CHAMP), 'ikkakumon': ('원뿔몬', g.CHAMP), 'kabuterimon': ('캅테리몬', g.CHAMP), 'birdramon': ('버드라몬', g.CHAMP), 'togemon': ('니드몬', g.CHAMP), 'leomon': ('레오몬', g.CHAMP), 'drimogemon': ('두리몬', g.CHAMP), 'blacktailmon': ('블랙가트몬', g.CHAMP), 'yukidarumon': ('눈사람몬', g.CHAMP), 'dobermon': ('도베르몬', g.CHAMP), 'garurumon_black': ('가루몬(흑)', g.CHAMP), 'unimon': ('유니몬', g.CHAMP), 'mojyamon': ('모야몬', g.CHAMP), 'wizarmon': ('위자몬', g.CHAMP), 'centarumon': ('켄터스몬', g.CHAMP), 'sukamon': ('스카몬', g.CHAMP), 'seadramon': ('시드라몬(새)', g.CHAMP), 'greymon': ('그레이몬(새)', g.CHAMP), 'tyrannomon': ('티라노몬(새)', g.CHAMP), 'airdramon': ('에어드라몬(새)', g.CHAMP), 'meramon': ('메라몬(새)', g.CHAMP), 'darktyrannomon': ('다크티라노몬', g.CHAMP), 'betamon': ('베타몬(새)', g.ROOKIE), 'picodevimon': ('피코데블몬', g.ROOKIE), 'gotsumon': ('울퉁몬', g.ROOKIE), 'ogremon': ('우가몬', g.CHAMP), 'kuwagamon': ('쿠가몬', g.CHAMP), 'vegiemon': ('베지몬', g.CHAMP), 'woodmon': ('우드몬', g.CHAMP), 'bakemon': ('고스몬', g.CHAMP), 'guardromon': ('가드로몬', g.CHAMP), 'snimon': ('스나이몬', g.CHAMP), 'etemon': ('에테몬', g.ULT), 'kingetemon': ('킹에테몬', g.MEGA), 'metaletemon': ('메탈에테몬', g.MEGA), 'herculeskabuterimon': ('헤라클레스캅테리몬', g.MEGA), 'holyangemon': ('홀리엔젤몬', g.ULT), 'seraphimon': ('세라피몬', g.MEGA), 'ophanimon': ('오파니몬', g.MEGA), 'metalgarurumon_black': ('메탈가루몬(흑)', g.MEGA), 'weregarurumon_black': ('워가루몬(흑)', g.ULT), 'knightmon': ('나이트몬', g.ULT), 'iceleomon': ('아이스레오몬', g.ULT), 'mammothmon': ('맘몬', g.ULT),
       'triceramon': ('트리케라몬', g.ULT), 'bluemeramon': ('블루메라몬', g.ULT), 'jureimon': ('쥬레이몬', g.ULT), 'digitamamon': ('디지타몬', g.ULT), 'phantomon': ('팬텀몬', g.ULT), 'blossomon': ('브롯사몬', g.ULT), 'metaltyrannomon': ('메탈티라노몬', g.ULT), 'skullgreymon': ('스컬그레이몬(새)', g.ULT), 'mastemon': ('마스테몬', g.ULT),
       'metalgreymon': ('메탈그레이몬(새)', g.ULT), 'metalgreymon_blue': ('메탈그레이몬(청·새)', g.ULT), 'deathmeramon': ('데드메라몬(새)', g.ULT), 'mamemon': ('콩알몬(새)', g.ULT), 'metalmamemon': ('메탈콩알몬', g.ULT), 'megadramon': ('메가드라몬', g.ULT), 'megaseadramon': ('메가시드라몬', g.ULT), 'vamdemon': ('묘티스몬', g.ULT), 'ladydevimon': ('레이디데블몬', g.ULT), 'angewomon': ('엔젤우몬', g.ULT), 'atlurkabuterimon_red': ('아트라캅테리몬(적색)', g.ULT), 'grappleomon': ('격투레오몬', g.ULT), 'andromon': ('안드로몬', g.ULT), 'zudomon': ('쥬드몬', g.ULT), 'cerberumon': ('케르베로스몬', g.ULT), 'lilimon': ('릴리몬', g.ULT), 'garudamon': ('가루다몬', g.ULT), 'pumpmon': ('펌프몬', g.ULT), 'boltmon': ('볼트몬', g.MEGA), 'blitzgreymon': ('블리츠그레이몬(새)', g.MEGA), 'omegamon': ('오메가몬', g.MEGA), 'omegamon_alter_s': ('오메가몬 Alter-S', g.MEGA), 'omegamon_zwart': ('오메가몬 즈왈트', g.MEGA), 'cresgarurumon': ('크레스가루몬', g.MEGA), 'mugendramon': ('파워드라몬', g.MEGA), 'wargreymon': ('워그레이몬', g.MEGA), 'blackwargreymon': ('블랙워그레이몬', g.MEGA), 'metalgarurumon': ('메탈가루몬', g.MEGA), 'metalseadramon': ('메탈시드라몬', g.MEGA), 'venomvamdemon': ('베놈묘티스몬', g.MEGA), 'skullmammon': ('스컬맘몬', g.MEGA), 'lilithmon': ('리리스몬', g.MEGA), 'demon': ('마왕몬', g.MEGA), 'bancholeomon': ('반쵸레오몬', g.MEGA), 'cherubimon_virtue': ('케루비몬(선)', g.MEGA), 'cherubimon_vice': ('케루비몬(악)', g.MEGA), 'hiandromon': ('하이안드로몬', g.MEGA), 'anubimon': ('아누비스몬', g.MEGA), 'vikemon': ('바이킹몬', g.MEGA), 'rosemon': ('로제몬', g.MEGA), 'plutomon': ('플루토몬', g.MEGA), 'saberleomon': ('샤벨레오몬', g.MEGA), 'plesiomon': ('프레시오몬', g.MEGA), 'princemamemon': ('프린스콩알몬', g.MEGA), 'banchomamemon': ('반쵸콩알몬(새)', g.MEGA), 'jijimon': ('지지몬', g.MEGA), 'holydramon': ('홀리드라몬', g.MEGA), 'gigaseadramon': ('기가시드라몬', g.MEGA), 'hououmon': ('피닉스몬', g.MEGA), 'piccolomon': ('피콜몬', g.ULT), 'piedmon': ('피에몬', g.MEGA), 'shellmon': ('쉘몬', g.CHAMP)}
SIZE_NEW = {'shellmon': 1.3, 'piccolomon': 0.8, 'vegiemon': 0.85, 'monochromon': 1.3, 'gabumon': 1.37, 'garurumon': 1.45, 'punimon': 0.57, 'poyomon': 0.57, 'botamon': 0.5, 'yukimibotamon': 0.5, 'pichimon': 0.6, 'nyokimon': 0.6, 'bubbmon': 0.5, 'yuramon': 0.6, 'plotmon': 0.85, 'angemon': 1.3, 'devimon': 1.3, 'nyaromon': 0.8, 'mochimon': 0.85, 'ikkakumon': 1.35, 'kabuterimon': 1.3, 'birdramon': 1.3, 'meramon': 1.3, 'togemon': 1.3, 'leomon': 1.3, 'drimogemon': 1.3, 'yukidarumon': 1.3, 'mammothmon': 1.4, 'dobermon': 1.3, 'garurumon_black': 1.45, 'unimon': 1.3, 'mojyamon': 1.3, 'centarumon': 1.3, 'gigaseadramon': 1.3, 'sukamon': 0.8}   # 가루몬: 머리 갈기 빼고 눈대중 (사용자 결정). 파피몬: 뿔 빼고 머리 높이를 아구몬(41)에 맞춘 배율 (기본 자세 머리 위 y=36 -> 30, 41/30). 게임 연결 시 pet.pyw에도 같은 배율 필요
KEEP_NEW = {'metalmamemon', 'mamemon', 'banchomamemon'}   # 콩알몬처럼 작게 두는 새 그림 (게임 연결 시 pet.pyw KEEP_SIZE에도 추가)
for d, (name, st) in NEW.items():
    fs = [p for p in [f'resource/디지몬/{d}/{d}_01.png'] if os.path.exists(p)] or sorted(glob.glob(f'resource/디지몬/{d}/*01*.png')) or sorted(glob.glob(f'resource/디지몬/{d}/{d}_1.png'))
    if fs:
        im = Image.open(fs[0]).convert('RGBA'); rows.setdefault(st, []).append((name, im, SIZE_NEW.get(d) or (1.0 if d in KEEP_NEW else fit_scale(im, st)), True))

order = [g.EGG, g.BABY1, g.BABY2, g.ROOKIE, g.CHAMP, g.ULT, g.MEGA]
CELL, PAD, LEFT = 145, 14, 110
H = {st: max(round(48 * SCALE * s) for _, _, s, _ in rows[st]) + 50 for st in order if st in rows}
Wd = LEFT + max(len(rows[st]) for st in H) * CELL + PAD
out = Image.new('RGBA', (Wd, sum(H.values()) + PAD * 2 + 30), (246, 246, 248, 255)); dr = ImageDraw.Draw(out)
dr.text((PAD, 8), '단계별 기본 자세 (게임 화면 크기, 초록 이름 = 새 그림)', font=bold, fill=(30, 30, 36))
y = 38
for st in order:
    if st not in rows:
        continue
    base = y + H[st] - 26
    dr.line((LEFT - 8, base, Wd - PAD, base), fill=(180, 180, 188), width=2)
    label = '알' if st == g.EGG else g.STAGE_NAME[st]
    dr.text((PAD, base - 40), label, font=bold, fill=(30, 30, 36))
    dr.text((PAD, base - 20), f'목표 키 {FIT[st]}px' if st in FIT else '', font=font, fill=(110, 110, 120))
    for i, (name, im, s, new) in enumerate(rows[st]):
        h48 = 48 * SCALE * s   # 높이 기준 (넓은 그림은 가로만 길어짐)
        big = im.resize((round(h48 * im.width / im.height), round(h48)), Image.LANCZOS if im.height > 48 else Image.NEAREST)
        big.putalpha(big.getchannel('A').point(lambda v: 255 if v >= 128 else 0))
        cx = LEFT + i * CELL + CELL // 2
        out.alpha_composite(big, (cx - big.width // 2, base - big.height))
        t = f'{name}' + (f' x{s:.2f}' if s > 1.005 else '')
        tw = dr.textlength(t, font=font)
        dr.text((cx - tw / 2, base + 4), t, font=font, fill=(20, 130, 60) if new else (60, 60, 70))
    y += H[st]
dst = os.path.join('레퍼런스', '단계별_크기_목업.png'); out.save(dst); print(dst, out.size)
