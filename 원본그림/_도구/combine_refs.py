"""첨부 이미지 여러 장을 번호·설명을 붙여 위에서 아래로 한 장에 묶는다 (개수 자유).
사용: python 원본그림/_도구/combine_refs.py <출력.png> "<설명1>" <그림1> ["<설명2>" <그림2> ...]
예: python 원본그림/_도구/combine_refs.py gpt분석/claude/에렉몬/첨부.png "공식 일러스트 (디자인 기준)" a.jpg "가루몬 시트 (화풍 기준)" 원본그림/garurumon/시트_원본.webp
"""
import sys
from PIL import Image, ImageDraw, ImageFont

out, rest = sys.argv[1], sys.argv[2:]
assert rest and len(rest) % 2 == 0, '설명과 그림을 짝으로 주세요'
pairs = list(zip(rest[0::2], rest[1::2]))
font = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 30)
H = 700
ims = []
for _, p in pairs:
    im = Image.open(p).convert('RGB')
    ims.append(im.resize((int(im.width * H / im.height), H), Image.LANCZOS))
W = max(i.width for i in ims) + 40
sheet = Image.new('RGB', (W, len(ims) * (H + 70) + 20), 'white')
d = ImageDraw.Draw(sheet)
y = 10
for n, ((label, _), im) in enumerate(zip(pairs, ims), 1):
    d.text((20, y), f'첨부 {n} – {label}', fill=(200, 0, 0), font=font)
    sheet.paste(im, (20, y + 50))
    y += H + 70
sheet.save(out)
print(out, sheet.size, f'{len(ims)}장')
