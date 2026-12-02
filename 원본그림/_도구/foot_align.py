"""02(걷기)를 01의 발 위치에 맞춰 좌우로 옮긴다 (사이트·게임에서 걸을 때 발이 미끄러지지 않게).
import_zip.py가 저장할 때 자동으로 쓰고, 이미 저장한 종은 직접 실행:
  python 원본그림/_도구/foot_align.py <폴더>... [--dry]
- 아래 12% 줄(발)의 실루엣이 가장 잘 겹치는 좌우 이동량을 찾음(-12~12화소)
- 겹침이 확실히 좋아질 때만 옮김(발을 일부러 움직인 02는 그대로)
- 옮기기 전 02는 원본그림/<폴더>/<폴더>_02_발맞춤전.png 로 보관, 톤다운전_96칸/ 의 02도 같이 옮김"""
import sys, os, shutil
from PIL import Image


def _mask(im, y0):
    a = im.getchannel('A')
    return {(x, y) for y in range(y0, im.height) for x in range(im.width) if a.getpixel((x, y))}


def best_shift(f1, f2, lim=12):
    """(이동량, 이동 전 어긋난 화소, 이동 후 어긋난 화소). 옮길 만하지 않으면 이동량 0."""
    y0 = round(f1.height * 0.88)
    m1, m2 = _mask(f1, y0), _mask(f2, y0)
    l, r = f2.getchannel('A').getbbox()[0::2]
    cost = {s: len(m1 ^ {(x + s, y) for x, y in m2}) for s in range(-lim, lim + 1)
            if 0 <= l + s and r + s <= f2.width}
    s = min(cost, key=lambda k: (cost[k], abs(k)))
    if s == 0 or cost[s] > cost[0] * 0.6:   # 확실히 나아질 때만
        return 0, cost[0], cost[0]
    return s, cost[0], cost[s]


def moved(im, s):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.paste(im, (s, 0)); return o


if __name__ == '__main__':
    dry = '--dry' in sys.argv
    for n in [a for a in sys.argv[1:] if a != '--dry']:
        g = os.path.join('resource', '디지몬', n)
        p1, p2 = (os.path.join(g, f'{n}_{i}.png') for i in ('01', '02'))
        s, c0, c1 = best_shift(Image.open(p1).convert('RGBA'), Image.open(p2).convert('RGBA'))
        print(n, '이동', s, '어긋난 화소', c0, '->', c1)
        if not s or dry:
            continue
        shutil.copy(p2, os.path.join('원본그림', n, f'{n}_02_발맞춤전.png'))
        for p in (p2, os.path.join('원본그림', n, '톤다운전_96칸', f'{n}_02.png')):
            if os.path.exists(p):
                moved(Image.open(p).convert('RGBA'), s).save(p)
