"""Stiffness of the final v7 and its neighbours, on v7_stiffness.py's model plus three things that one leaves out.

    python -X utf8 tools/twin/v7_final.py solid   # solid model of each case, about 40 s; writes v7_final.json
    python -X utf8 tools/twin/v7_final.py solid 'printed caps (D-561)'   # only that case, the others stay in the file
    python -X utf8 tools/twin/v7_final.py         # movement at the tool, um at 200 N, from that file

New here: the head may ride higher over the X roller (rise), the clamp may sit lower on the spindle (slide), and the tram plate has its
62 wide slot (open at the top, down to 580 in v7C; it follows the rise, because the motor mount stays where it is).
Block places c1, c2 are measured against the clamp's screw rows, 495.3 and 559.3. Calculated, not measured.
Printed end caps (D-561, what is drawn): X counts as an open tube, because its caps are only pressed in. Y: the tube alone plus two PETG caps in shear,
15 thick; soft = a tenth of that, as for the steel plates (ASSUMED), and once with the caps doing nothing.
"""
import contextlib, io, json, multiprocessing as mp, os, pathlib, sys, tempfile
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import tool_deflection as td                                             # noqa: E402
import v7_stiffness as v                                                 # noqa: E402
OUT, SLOT, TUBE = HERE / 'v7_final.json', 580., (-83, 88)
PETG = 2000 / 2 / 1.37                                                  # shear, N/mm2
SHORT = (-77, 82)                                                        # X tube 12 shorter, so that its end plates fit in the old length
# name: c1, c2, rise of the nose, slide of the clamp, X tube, X ends closed, bottom piece, rail
CASES = {'v7C': (527.3, 591.3, 0, 0, TUBE, 0, 6, (274., 624.)), 'v7C, rollers closed': (527.3, 591.3, 0, 0, SHORT, 1, 6, (274., 624.)),
         'final': (518.5, 598.5, 17, 10.5, SHORT, 1, 6, (272.3, 672.3)), 'final, X roller open': (518.5, 598.5, 17, 10.5, TUBE, 0, 6, (272.3, 672.3)),
         'final, blocks 90 apart': (518.5, 608.5, 17, 10.5, SHORT, 1, 6, (272.3, 672.3)), 'clamp not moved': (518.5, 598.5, 6.5, 0, SHORT, 1, 6, (272.3, 672.3)),
         '508/598, lower blocks on 3 screws': (508., 598., 17, 0, SHORT, 1, 6, (272.3, 672.3)), 'v7G as its script draws it': (522.8, 622.8, 13.6, 0, (-85, 85), 1, 3, (292., 692.)),
         'printed caps (D-561)': (518.5, 598.5, 6.5, 0, (-79, 84), 0, 6, (272.3, 672.3))}


def bend(c, slot):
    """Bending of the tram plate, relative: (soft, stiff = the clamp's foot, Z 487.8 to 566.8, holds it flat)."""
    z = np.linspace(470, 690, 8801); r = lambda q: np.clip(z - q, 0, None); p = c[1] - c[0]
    m = (r(495.3) - r(559.3)) / 64 - (r(c[0] - 13) + r(c[0] + 13) - r(c[1] - 13) - r(c[1] + 13)) / 2 / p
    e = m ** 2 / np.where(z > slot, 83 / 145, 1.); return np.array([e.sum(), e[(z <= 487.8) | (z >= 566.8)].sum()])


def one(n):
    import v6_z_stiffness as vz
    c1, c2, rise, slide, tube, closed, tb, rail = CASES[n]; tmp = pathlib.Path(tempfile.gettempdir()) / ('v7_final_%d.json' % os.getpid())
    v.OUT, vz.NUT_TOP = tmp, 381.8 + slide; v.SOLID = {n: (tube, closed, 0, tb, (c1, c2), rail, float(rise - slide))}
    with contextlib.redirect_stdout(io.StringIO()): v.solid()
    r = json.loads(tmp.read_text())[n]; tmp.unlink(); return n, r


def main():
    pl = json.loads(OUT.read_text()); nose = td.NOSE; lever = 527.3 - (nose - td.STICK); base = bend((527.3, 591.3), SLOT); ref = None
    print('Movement at the tool, um at 200 N, without the cutter. Mean of six cases (range); last: mean of X and Y, against v7C')
    for n, (c1, c2, rise, slide, _, _, _, _) in CASES.items():
        c, up = (c1, c2), rise - slide; td.NOSE = nose + slide; q = bend(c, SLOT - up) / base * ((lever - slide) / lever) ** 2 / v.tram(c)
        printed = n.startswith('printed'); tube, cap = v.sway(80, 80, 4, 150), 2 * PETG * 15 * 80 / 80
        for t, hold in ((15, 1), (15, 0)) if printed else ((12, 0), (15, 0)):
            if t == 15 and 'final' not in n and n != 'clamp not moved' and not printed: continue
            d = dict(v.V['v7G'] if 'v7G' in n else dict(v.M, rx=v.M['rx'] if n == 'v7C' else v.closed(80, 80)), z=c, lift=up, plate=n, tram=tuple(v.S12 * q * (12 / t) ** 3))
            if printed: d.update(rx=(tube[0] + hold * cap / 10, tube[1] + hold * cap), ry=v.web(80, 4, 150))
            a = np.array([sum(u for k, u in v.move(d, s, i, pl).items() if not k.startswith('tool,')) for s in (True, False) for i in range(3)]); m = a[:, :2].mean(); ref = ref or m
            print('%-38s' % (n + (', tram plate 15' if t == 15 and not printed else '') + (', caps loose' if printed and not hold else '')), '  '.join('%s %4.1f (%2.0f to %3.0f)' % (k, a[:, j].mean(), a[:, j].min(), a[:, j].max()) for j, k in enumerate('XYZ')), '  %.1f %+.0f %%' % (m, 100 * (m / ref - 1)))
    td.NOSE = nose


if __name__ == '__main__':
    if 'solid' in sys.argv:
        todo = [n for n in CASES if n in sys.argv] or list(CASES); old = json.loads(OUT.read_text()) if len(todo) < len(CASES) else {}
        with mp.Pool(min(4, len(todo))) as p: OUT.write_text(json.dumps({**old, **dict(p.map(one, todo, chunksize=1))}, indent=1))
    main()
