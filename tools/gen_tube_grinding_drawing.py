"""Drawing for a grinding quote: the three V6 tubes that carry rails. Sizes from docs/bom.csv G16 and
Type_0_v6 (14 Dec 2026). Writes docs/sketches/v6-tube-grinding.pdf and .png. Run: python tools/gen_tube_grinding_drawing.py"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'sketches', 'v6-tube-grinding')
TUBES = [('A', '2 off', '120 x 80 x 6 RHS', 80, 120, 6, 710, 5.0), ('B', '1 off', '120 x 120 x 8 SHS', 120, 120, 8, 810, 7.0)]
RED = '#c0392b'
fig, axes = plt.subplots(2, 2, figsize=(11.7, 8.3), gridspec_kw=dict(width_ratios=[1, 2.6], top=0.89, bottom=0.2, hspace=0.35))
for (ref, n, size, w, h, t, L, left), (a, b) in zip(TUBES, axes):
    a.add_patch(FancyBboxPatch((-w / 2, 0), w, h, boxstyle='round,pad=0,rounding_size=%g' % (1.5 * t), fc='#cfd8dc', ec='k'))
    a.add_patch(FancyBboxPatch((-w / 2 + t, t), w - 2 * t, h - 2 * t, boxstyle='round,pad=0,rounding_size=%g' % t, fc='w', ec='k'))
    b.add_patch(Rectangle((0, 0), L, h, fc='#cfd8dc', ec='k'))
    b.plot([0, L, None, 0, L], [t, t, None, h - t, h - t], 'k--', lw=0.7)
    for y, name, off, va in ((h, 'Face 1', 6, 'bottom'), (0, 'Face 2', -6, 'top')):
        a.plot([-w / 2 + 1.5 * t, w / 2 - 1.5 * t], [y, y], color=RED, lw=3.5)
        b.plot([0, L], [y, y], color=RED, lw=3.5)
        b.text(L / 2, y + off, name + ': grind full length', color=RED, ha='center', va=va, fontsize=10)
    a.annotate('', (-w / 2, -24), (w / 2, -24), arrowprops=dict(arrowstyle='<->'))
    a.text(0, -28, '%d' % w, ha='center', va='top')
    a.annotate('', (w / 2 + 14, 0), (w / 2 + 14, h), arrowprops=dict(arrowstyle='<->'))
    a.text(w / 2 + 18, h / 2, '%d before\ngrinding' % h, va='center')
    a.text(0, h / 2, 'wall %d' % t, ha='center', va='center')
    b.annotate('', (0, -40), (L, -40), arrowprops=dict(arrowstyle='<->'))
    b.text(L / 2, -44, '%d' % L, ha='center', va='top')
    b.set_title('%s: %s, %s, mild steel. Leave at least %g wall on the ground faces' % (ref, n, size, left), fontsize=11, loc='left')
    a.set_xlim(-85, 135); a.set_ylim(-50, 140); b.set_xlim(-15, 825); b.set_ylim(-60, 140)
    for q in (a, b):
        q.set_aspect('equal'); q.axis('off')
fig.suptitle('Grind two opposite faces of three steel tubes (linear rail mounting faces). For quotation. All sizes in mm.', fontsize=13)
fig.text(0.06, 0.02, '1. Faces 1 and 2 (red) only. Take off as little as needed to clean up the full length.\n'
         '2. Flatness of each face: 0.02 over the full length. Faces 1 and 2 parallel: 0.02.\n'
         '3. Tube A: grind the pair in the same set-up, finished heights equal within 0.02. The exact height does not matter.\n'
         '4. Rail screw holes (M5) are drilled and tapped by us after grinding. Remove sharp edges.\n'
         '5. Tubes are new hollow section and may arrive bowed or twisted. If the faces cannot clean up with the wall above, please say.',
         fontsize=10, va='bottom', linespacing=1.5)
for e in ('pdf', 'png'):
    fig.savefig(OUT + '.' + e, dpi=110)
