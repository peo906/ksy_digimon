"""진화표 작업 폴더 만들기: 개편안 v2.8 진화 갈래 + 그림이 있는 종의 01번 그림 복사 + 설명 md.
사용 (프로젝트 루트에서): python 원본그림/_도구/evo_chart.py
새 그림을 추가하면 HAVE 에 '이름': '폴더' 한 줄 넣고 다시 실행."""
import os, re, shutil

# 그림이 있는 종: 이름 -> resource/디지몬 폴더
HAVE = {
    '알': 'egg', '깜몬': 'botamon', '코로몬': 'koromon', '푸니몬': 'punimon', '포요몬': 'poyomon', '토코몬': 'tokomon', '뿔몬': 'tsunomon',
    '아구몬': 'agumon', '베타몬': 'betamon', '파피몬': 'gabumon', '파닥몬': 'patamon',
    '그레이몬': 'greymon', '데블몬': 'devimon', '에어드라몬': 'airdramon', '티라노몬': 'tyrannomon',
    '메라몬': 'meramon', '시드라몬': 'seadramon', '워매몬': 'numemon', '가루몬': 'garurumon', '엔젤몬': 'angemon',
    '모노크로몬': 'monochromon', '터스크몬': 'tuskmon', '시라몬': 'coelamon',
    '메탈그레이몬': 'metalgreymon', '메탈그레이몬(청)': 'metalgreymon_blue', '스컬그레이몬': 'skullgreymon', '마스테몬': 'mastemon',
    '콩알몬': 'mamemon', '퍼펫몬': 'monzaemon', '워가루몬': 'weregarurumon', '메가드라몬': 'megadramon',
    '메가시드라몬': 'megaseadramon', '메탈티라노몬': 'metaltyrannomon', '트리케라몬': 'triceramon',
    '묘티스몬': 'vamdemon', '레이디데블몬': 'ladydevimon', '데드메라몬': 'deathmeramon', '메탈콩알몬': 'metalmamemon',
    '워그레이몬': 'wargreymon', '블리츠그레이몬': 'blitzgreymon', '블랙워그레이몬': 'blackwargreymon',
    '스컬맘몬': 'skullmammon', '파워드라몬': 'mugendramon', '반쵸콩알몬': 'banchomamemon',
    '메탈시드라몬': 'metalseadramon', '신퍼펫몬': 'shinmonzaemon', '메탈가루몬': 'metalgarurumon',
    '리리스몬': 'lilithmon', '마왕몬': 'demon', '베놈묘티스몬': 'venomvamdemon', '볼트몬': 'boltmon',
    '오메가몬 Alter-S': 'omegamon_alter_s', '오메가몬 즈왈트': 'omegamon_zwart', '아트라캅테리몬': 'atlurkabuterimon_red', '격투레오몬': 'grappleomon', '반쵸레오몬': 'bancholeomon', '안드로몬': 'andromon', '하이안드로몬': 'hiandromon', '쥬드몬': 'zudomon', '케르베로스몬': 'cerberumon', '아누비스몬': 'anubimon', '바이킹몬': 'vikemon', '릴리몬': 'lilimon', '로제몬': 'rosemon', '플루토몬': 'plutomon', '가루다몬': 'garudamon', '유니몬': 'unimon', '샤벨레오몬': 'saberleomon', '프레시오몬': 'plesiomon', '모야몬': 'mojyamon', '펌프몬': 'pumpmon', '프린스콩알몬': 'princemamemon', '지지몬': 'jijimon', '위자몬': 'wizarmon', '켄터스몬': 'centarumon', '홀리드라몬': 'holydramon', '기가시드라몬': 'gigaseadramon', '피닉스몬': 'hououmon', '스카몬': 'sukamon', '케루비몬(선)': 'cherubimon_virtue', '크레스가루몬': 'cresgarurumon', '오메가몬': 'omegamon', '야옹몬': 'nyaromon', '둥실몬': 'pukamon', '어니몬': 'pyocomon', '모티몬': 'mochimon', '시드몬': 'tanemon', '하얀몬': 'yukimibotamon', '피치몬': 'pichimon', '새싹몬': 'nyokimon', '뽀글몬': 'bubbmon', '유라몬': 'yuramon', '에렉몬': 'elecmon', '쉬라몬': 'gomamon', '플롯트몬': 'plotmon', '가트몬': 'tailmon', '피요몬': 'piyomon', '텐타몬': 'tentomon', '팔몬': 'palmon', '원뿔몬': 'ikkakumon', '캅테리몬': 'kabuterimon', '버드라몬': 'birdramon', '니드몬': 'togemon', '레오몬': 'leomon', '두리몬': 'drimogemon', '블랙가트몬': 'blacktailmon', '눈사람몬': 'yukidarumon', '메탈가루몬(흑)': 'metalgarurumon_black', '워가루몬(흑)': 'weregarurumon_black', '나이트몬': 'knightmon', '아이스레오몬': 'iceleomon', '맘몬': 'mammothmon', '도베르몬': 'dobermon', '가루몬(흑)': 'garurumon_black', '에테몬': 'etemon', '킹에테몬': 'kingetemon', '메탈에테몬': 'metaletemon', '헤라클레스캅테리몬': 'herculeskabuterimon', '홀리엔젤몬': 'holyangemon', '세라피몬': 'seraphimon', '오파니몬': 'ophanimon', '엔젤우몬': 'angewomon',
}

# 개편안 v2.8 2~5장 (v2.8: 어드벤처 피요몬·텐타몬·팔몬 계열 추가): 출발 -> [대표, 기타...]
BABY = [('깜몬', '코로몬', ['아구몬', '베타몬']), ('푸니몬', '뿔몬', ['파피몬', '에렉몬']),
        ('포요몬', '토코몬', ['파닥몬']), ('하얀몬', '야옹몬', ['플롯트몬']), ('피치몬', '둥실몬', ['쉬라몬']),
        ('새싹몬', '어니몬', ['피요몬']), ('뽀글몬', '모티몬', ['텐타몬']), ('유라몬', '시드몬', ['팔몬'])]
EVO = [
    ('성장기 → 성숙기', {
        '아구몬': '그레이몬 티라노몬 메라몬 모노크로몬 에어드라몬 워매몬',
        '베타몬': '시드라몬 데블몬 시라몬 터스크몬 에어드라몬 워매몬',
        '파피몬': '가루몬 그레이몬 레오몬 엔젤몬 가트몬 원뿔몬 눈사람몬 두리몬 캅테리몬 워매몬',
        '에렉몬': '레오몬 가루몬 가루몬(흑) 버드라몬 스카몬 켄터스몬',
        '파닥몬': '엔젤몬 데블몬 가루몬 가트몬 블랙가트몬 유니몬 두리몬 위자몬 켄터스몬 버드라몬 워매몬',
        '플롯트몬': '가트몬 블랙가트몬 원뿔몬 유니몬 두리몬 도베르몬 위자몬 스카몬',
        '쉬라몬': '원뿔몬 시드라몬 레오몬 눈사람몬 모야몬 워매몬',
        '피요몬': '버드라몬 에어드라몬 레오몬 모노크로몬 유니몬 캅테리몬 워매몬',
        '텐타몬': '캅테리몬 가트몬 모노크로몬 워매몬',
        '팔몬': '니드몬 모야몬 레오몬 시라몬 워매몬'}),
    ('성숙기 → 완전체', {
        '그레이몬': '메탈그레이몬 메탈그레이몬(청) 스컬그레이몬',
        '데블몬': '묘티스몬 레이디데블몬 데드메라몬 메탈그레이몬(청)',
        '에어드라몬': '메가드라몬 메탈그레이몬(청) 메가시드라몬 가루다몬',
        '티라노몬': '메탈티라노몬 트리케라몬 콩알몬', '메라몬': '데드메라몬 콩알몬 가루다몬',
        '시드라몬': '메가시드라몬 콩알몬', '워매몬': '퍼펫몬',
        '가루몬': '워가루몬 메탈콩알몬 퍼펫몬 쥬드몬 펌프몬', '가루몬(흑)': '워가루몬(흑) 케르베로스몬',
        '레오몬': '격투레오몬 아이스레오몬 나이트몬 퍼펫몬 쥬드몬', '엔젤몬': '홀리엔젤몬 안드로몬 레이디데블몬 나이트몬',
        '가트몬': '엔젤우몬 홀리엔젤몬 레이디데블몬 릴리몬', '블랙가트몬': '레이디데블몬 묘티스몬',
        '원뿔몬': '쥬드몬 메가시드라몬', '눈사람몬': '맘몬 메탈콩알몬 퍼펫몬', '스카몬': '에테몬 콩알몬',
        '유니몬': '맘몬 홀리엔젤몬', '두리몬': '안드로몬 콩알몬', '도베르몬': '케르베로스몬', '모야몬': '퍼펫몬 맘몬',
        '모노크로몬': '트리케라몬 메탈콩알몬 메탈티라노몬', '터스크몬': '메가드라몬 트리케라몬 메탈티라노몬',
        '켄터스몬': '나이트몬 안드로몬', '위자몬': '펌프몬 묘티스몬 데드메라몬', '시라몬': '메가시드라몬 쥬드몬',
        '버드라몬': '가루다몬 메가드라몬 스컬그레이몬 데드메라몬',
        '캅테리몬': '아트라캅테리몬 스컬그레이몬 엔젤우몬 안드로몬',
        '니드몬': '릴리몬 펌프몬 가루다몬 레이디데블몬'}),
    ('완전체 → 궁극체', {
        '메탈그레이몬': '워그레이몬 블리츠그레이몬', '메탈그레이몬(청)': '블리츠그레이몬 블랙워그레이몬',
        '스컬그레이몬': '블랙워그레이몬 스컬맘몬', '메가드라몬': '파워드라몬 블리츠그레이몬', '메탈티라노몬': '파워드라몬',
        '콩알몬': '반쵸콩알몬 프린스콩알몬', '메가시드라몬': '메탈시드라몬 기가시드라몬', '퍼펫몬': '신퍼펫몬 지지몬',
        '워가루몬': '메탈가루몬 크레스가루몬', '워가루몬(흑)': '메탈가루몬(흑) 크레스가루몬',
        '격투레오몬': '반쵸레오몬 샤벨레오몬', '아이스레오몬': '샤벨레오몬 바이킹몬', '홀리엔젤몬': '세라피몬 케루비몬(선) 피닉스몬',
        '엔젤우몬': '오파니몬 홀리드라몬', '레이디데블몬': '리리스몬 마왕몬 로제몬', '묘티스몬': '베놈묘티스몬 마왕몬',
        '쥬드몬': '바이킹몬 프레시오몬', '맘몬': '스컬맘몬 바이킹몬', '에테몬': '메탈에테몬 킹에테몬',
        '케르베로스몬': '아누비스몬 플루토몬', '안드로몬': '하이안드로몬 볼트몬', '메탈콩알몬': '메탈가루몬',
        '트리케라몬': '워그레이몬 파워드라몬 헤라클레스캅테리몬', '데드메라몬': '볼트몬', '나이트몬': '샤벨레오몬', '펌프몬': '볼트몬 로제몬',
        '가루다몬': '피닉스몬 아누비스몬', '아트라캅테리몬': '헤라클레스캅테리몬 홀리드라몬', '릴리몬': '로제몬 홀리드라몬'}),
]
JOGRESS = [('워그레이몬', '메탈가루몬', '오메가몬', '궁극체'), ('블리츠그레이몬', '크레스가루몬', '오메가몬 Alter-S', '궁극체'),
           ('블랙워그레이몬', '메탈가루몬(흑)', '오메가몬 즈왈트', '궁극체'), ('엔젤우몬', '레이디데블몬', '마스테몬', '완전체')]

OUT = '진화표_작업'
SRC = os.path.join('resource', '디지몬')


def first_png(folder):
    d = os.path.join(SRC, folder)
    if os.path.exists(os.path.join(d, f'{folder}_01.png')):   # 새 그림이 있으면 새 그림 우선
        return os.path.join(d, f'{folder}_01.png')
    return os.path.join(d, sorted(f for f in os.listdir(d) if f.endswith('.png'))[0])   # 01번(또는 옛 형식의 가장 작은 번호 = 기본 자세)


def second_png(folder):
    """기본 자세 02(걷기). 새 그림은 폴더_02.png, 옛 형식은 두 번째로 작은 번호. 없으면 None"""
    d = os.path.join(SRC, folder)
    if os.path.exists(os.path.join(d, f'{folder}_01.png')):
        p = os.path.join(d, f'{folder}_02.png')
        return p if os.path.exists(p) else None
    num = lambda f: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', f)]   # metalgreymon_2 < metalgreymon_10
    old = sorted((f for f in os.listdir(d) if f.endswith('.png')), key=num)
    return os.path.join(d, old[1]) if len(old) > 1 else None


def mark(n):
    return f'**{n}** ✅' if n in HAVE else f'{n} ❌'


# 단계별 종 목록 (등장 순서대로)
stages = {'알': ['알'], '유아기': [b for b, _, _ in BABY], '유년기': [k for _, k, _ in BABY], '성장기': [], '성숙기': [], '완전체': [], '궁극체': [],
          '조그레스 결과': [r for _, _, r, _ in JOGRESS]}
for _, _, rs in BABY:
    stages['성장기'] += rs
for (title, table), (src_st, dst_st) in zip(EVO, [('성장기', '성숙기'), ('성숙기', '완전체'), ('완전체', '궁극체')]):
    for s, cs in table.items():
        for c in cs.split():
            if c not in stages[dst_st]:
                stages[dst_st].append(c)
for st in stages:
    stages[st] = list(dict.fromkeys(stages[st]))

all_names = [n for v in stages.values() for n in v]
unknown = [n for n in HAVE if n not in all_names]
assert not unknown, f'진화표에 없는 이름: {unknown}'

# 그림 복사
img = os.path.join(OUT, '그림')
shutil.rmtree(img, ignore_errors=True); os.makedirs(img)
for n, f in HAVE.items():
    shutil.copy(first_png(f), os.path.join(img, f'{n}.png'))
    p2 = second_png(f)   # 웹사이트 도감에서 그림을 누르면 01/02를 번갈아 보여 줌
    if p2:
        shutil.copy(p2, os.path.join(img, f'{n}_02.png'))

# md
L = ['# 디지몬 진화표 (작업용)', '',
     '이 폴더는 진화표 이미지를 만들기 위한 자료입니다. 기준은 `디지몬_진화시스템_통합개편안_v2.8.md` 2~7장입니다.', '',
     '- `그림/이름.png`: 그림이 완성된 디지몬의 기본 자세(01번) 그림입니다. 파일 이름이 디지몬 이름입니다.',
     '- ✅ 그림 있음 (굵게), ❌ 아직 없음. 그림이 없는 종은 진화표에서 빈 칸·실루엣·회색 처리 등으로 구분해 주세요.',
     '- 진화 갈래의 첫 번째 후보가 대표 후보이고, 나머지는 기타 후보입니다.',
     '- 그림 크기는 종마다 다릅니다. 옛 그림(깜몬~신퍼펫몬 등 18종)은 작은 칸, 새 그림은 96x96입니다. 진화표에서는 크기를 맞춰 배치해 주세요.',
     '- 알에서 유아기 5종 중 하나가 나옵니다(지금 게임에는 깜몬 알만 있음).', '']
done = sum(n in HAVE for n in all_names)
L += ['## 1. 진행률', '', f'전체 {len(all_names)}종 중 **{done}종 완성** ({done * 100 // len(all_names)}%)', '',
      '| 단계 | 완성 / 전체 | 없는 종 |', '|---|---|---|']
for st, ns in stages.items():
    miss = [n for n in ns if n not in HAVE]
    L.append(f'| {st} | {len(ns) - len(miss)} / {len(ns)} | {", ".join(miss) or "-"} |')
L += ['', '## 2. 유아기 → 유년기 → 성장기', '', '| 유아기 | 유년기 (고정) | 성장기 후보 |', '|---|---|---|']
for b, k, rs in BABY:
    L.append(f'| {mark(b)} | {mark(k)} | {", ".join(mark(r) for r in rs)} |')
for title, table in EVO:
    L += ['', f'## {3 + [t for t, _ in EVO].index(title)}. {title}', '', '| 출발 | 대표 후보 | 기타 후보 |', '|---|---|---|']
    for s, cs in table.items():
        c = cs.split()
        L.append(f'| {mark(s)} | {mark(c[0])} | {", ".join(mark(x) for x in c[1:]) or "-"} |')
L += ['', '## 6. 조그레스', '', '| 재료 A | 재료 B | 결과 | 재료 단계 |', '|---|---|---|---|']
for a, b, r, st in JOGRESS:
    L.append(f'| {mark(a)} | {mark(b)} | {mark(r)} | {st} |')
L += ['', '## 7. 그림 파일 목록', '', '| 이름 | 파일 | 원본 폴더 |', '|---|---|---|']
for n, f in HAVE.items():
    L.append(f'| {n} | `그림/{n}.png` | `resource/디지몬/{f}` |')
with open(os.path.join(OUT, '진화트리_설명.md'), 'w', encoding='utf-8') as fp:
    fp.write('\n'.join(L) + '\n')
print('ok', done, '/', len(all_names), '그림', len(HAVE))
