# 갈무리(OFL)를 가로로만 살짝 두껍게: '통/동', '틀/들'이 뭉개지지 않음
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools import subset
src, out, px, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
sx, sy = (float(v) for v in (sys.argv[5:7] or (1, 1)))  # 가로, 세로 늘이기
f = TTFont(src)
o = subset.Options(); o.layout_features = []; o.hinting = False
s = subset.Subsetter(o); s.populate(text=open('/tmp/w/chars.txt', encoding='utf8').read() + '통과틀린몸동들'); s.subset(f)
d = round(f['head'].unitsPerEm / px * k); gs = f.getGlyphSet(); new = {}
thin = {f.getBestCmap().get(ord(c)) for c in 'MWNmw'}  # 두껍게 하면 W가 U처럼 뭉개짐
for n in f.getGlyphOrder():
    pen = TTGlyphPen(None); rec = DecomposingRecordingPen(gs); gs[n].draw(rec)
    rec.replay(TransformPen(pen, (sx, 0, 0, sy, 0, 0)))
    if d and n not in thin: rec.replay(TransformPen(pen, (sx, 0, 0, sy, d, 0)))
    new[n] = pen.glyph()
for n, g in new.items():
    f['glyf'][n] = g; a, l = f['hmtx'][n]; f['hmtx'][n] = (round(a * sx) + (d // 2 if a else 0), round(l * sx))
for t, ks in (('hhea', ('ascent', 'descent')), ('OS/2', ('sTypoAscender', 'sTypoDescender', 'usWinAscent', 'usWinDescent'))):
    for q in ks: setattr(f[t], q, round(getattr(f[t], q) * sy))
# W, M, N, m, w 는 원래 모양이 U, n 처럼 보여서 도트로 새로 찍음
DOT = {
 'W': '##.....##/##.....##/##.....##/##.....##/##..#..##/##.###.##/#########/####.####/###...###/##.....##',
 'M': '##.....##/###...###/####.####/#########/##.###.##/##..#..##/##.....##/##.....##/##.....##/##.....##',
 'N': '##....##/###...##/####..##/#####.##/##.#####/##..####/##...###/##....##/##....##/##....##',
 'm': '#######./##.##.##/##.##.##/##.##.##/##.##.##/##.##.##/##.##.##',
 'w': '##....##/##....##/##.##.##/##.##.##/########/.######./.##..##.',
}
if px == 16:
    u = f['head'].unitsPerEm / 16
    for ch, rows in DOT.items():
        rows = rows.split('/'); pen = TTGlyphPen(None); n = f.getBestCmap()[ord(ch)]
        for i, row in enumerate(rows):
            y0 = round((len(rows) - 1 - i) * u * sy); y1 = round((len(rows) - i) * u * sy); x = 0
            while x < len(row):
                if row[x] != '#': x += 1; continue
                e = x
                while e < len(row) and row[e] == '#': e += 1
                a, z = round(x * u * sx), round(e * u * sx)
                pen.moveTo((a, y0)); pen.lineTo((a, y1)); pen.lineTo((z, y1)); pen.lineTo((z, y0)); pen.closePath(); x = e
        f['glyf'][n] = pen.glyph(); f['hmtx'][n] = (round((max(map(len, rows)) + 1) * u * sx), 0)
for r in f['name'].names:
    if r.nameID in (1, 3, 4, 6, 16): r.string = 'Body101Pixel'
f.save(out)
