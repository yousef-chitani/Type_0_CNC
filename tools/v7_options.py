"""Picks the set of options that adds most to v7C under £5,500 (tries every set). Prices inc VAT, 26 Dec 2026.

    python -X utf8 tools/v7_options.py

Worth = weighted points of tools/v7_matrix.py: stiffness from tools/twin/v7_final.py (0.05 per um), the rest judged. K I Metals: ex VAT x 1.2.
R = read on a live page, C = calculated from read prices, G = guessed."""
import itertools
BASE, CAP, KEEP = 5501.58, 5500.00, 0.0
FX = .9 * .782                                                           # LiMo: 10 % off from $500; $1 = £0.782 (26 Dec 2026)
um = lambda x: .05 * x
#        name: (£, worth, basis)
OPT = {
    'Y rollers: 153 long, 4 end plates': (1.2 * (.316 * 9.27 + 1 - .024 * 22.67), um(5.8), 'C'),
    'X roller: 159 long, 2 end plates': (1.2 * (.240 * 9.27 + 1 - .012 * 38.36), um(1.6), 'C'),
    'M6 rods, nuts and washers for both': (3 * 2.19 + 1.19 + 2.19, um(.1), 'R'),
    'Z rails 400, blocks 80 apart': ((33.80 - 32.43) * FX, um(6.1), 'R'),
    'tram plate 15 thick': (1.2 * .145 * (37.64 - 30.13), um(2.1), 'C'),
    'three BF12 risers in steel': (8.04, .045, 'R'),
    'slope strips and riser collars, printed': (0.00, .06, 'G'),
    'brace behind the Z plate': (1.2 * (.12 * 15.66 + 2) + 1, um(.5), 'C'),
    '1605 screw on Z': ((81.75 - 76.39) * FX + 33, .02, 'G'),
    'straightedge 500': (49.97, .105, 'R'),
    'steel plate behind the beam': (17.50, um(1), 'G'),
    'Z screw without BK10 and BF10': ((54.89 + 3.69 - 71.39) * FX, 0, 'R'),
    'enclosure doors 4 mm polycarbonate, not 6': (2 * (19.43 - 26.74), -.01, 'R'),
    'mini PC memory: Hynix, not Crucial': (25.00 - 31.55, 0, 'R'),
    '10 fixed tools, open, not 14': (-81.56, -.34, 'G'),
    'Einhell compressor': (109.99 - 149.00, -.10, 'R'),
    'Huanyang HY drive': (-44.00, -.12, 'R'),
}
NEEDS = {'Y rollers: 153 long, 4 end plates': 'M6 rods, nuts and washers for both', 'X roller: 159 long, 2 end plates': 'M6 rods, nuts and washers for both'}


def main():
    names = list(OPT); best = []
    for pick in itertools.product((0, 1), repeat=len(names)):
        s = {n for n, k in zip(names, pick) if k}; cost = BASE + sum(OPT[n][0] for n in s)
        if cost <= CAP - KEEP and all(NEEDS[n] in s for n in s if n in NEEDS): best.append((sum(OPT[n][1] for n in s), cost, sorted(s, key=names.index)))
    best.sort(key=lambda b: (-b[0], b[1]))
    for w, c, s in best[:3]:
        print('worth %+.2f, total £%.2f' % (w, c)); [print('   %8.2f  %+.3f  %s  %s' % (*OPT[n][:2], OPT[n][2], n)) for n in s]


if __name__ == '__main__': main()
