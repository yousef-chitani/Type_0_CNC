"""Sketch for the owner: X roller wall and ends raised behind the Z plate (A5), to scale.

Sizes: Type_0_v6, cad/v6/mod_x_roller.py and tools/v6_z_stiffness.py. Run: python tools/v6_taller_roller_sketch.py
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                                      # noqa: E402
from matplotlib.patches import Circle, Rectangle                     # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'sketches', 'v6-taller-x-roller.png')
OLD, NEW, STEEL = '#c9d3dc', '#f2a65a', '#8a96a3'


def box(ax, a0, a1, z0, z1, c, **k):
    ax.add_patch(Rectangle((a0, z0), a1 - a0, z1 - z0, fc=c, ec='#333', lw=.8, **k))


fig, (s, b) = plt.subplots(1, 2, figsize=(12.5, 8))
# side view: Y to the right, Z up
for t, (y, c) in {'z': (536.5, OLD)}.items():
    box(s, 528.5, 536.5, 274, 624, NEW), box(s, y, 548.5, 274, 624, c)
box(s, 513.5, 528.5, 274, 624, STEEL)
box(s, 548.5, 676.5, 460, 540, OLD, alpha=.6), box(s, 548.5, 558.5, 465, 540, OLD)
box(s, 548.5, 608.5, 540, 624, NEW, alpha=.6), box(s, 548.5, 558.5, 540, 624, NEW)
box(s, 548.5, 673.5, 277, 280, STEEL), box(s, 548.5, 551.5, 277, 324, STEEL)
box(s, 556.5, 676.5, 310, 430, '#e4e4e4'), box(s, 564.5, 668.5, 318, 422, 'w')
for z in (280, 435):
    box(s, 585, 648, z, z + 25, STEEL)
box(s, 547, 590, 576, 590, '#6fae75')
s.annotate('Z sensor: window\nin the raised wall', (590, 583), (630, 575), arrowprops=dict(arrowstyle='->'))
s.annotate('raised by 84:\nfront wall and the front\n60 of both end plates', (600, 615), (618, 618), arrowprops=dict(arrowstyle='->'))
s.annotate('8 added in front\n(plate 12 to 20)', (532, 400), (428, 395), arrowprops=dict(arrowstyle='->'))
s.annotate('Z rail', (520, 330), (455, 325), arrowprops=dict(arrowstyle='->'))
s.text(616, 500, 'X roller box', ha='center'), s.text(616, 370, 'beam', ha='center')
s.set(xlim=(420, 720), ylim=(260, 650), title='From the side (front of the machine on the left)', xlabel='Y', ylabel='Z')
# from behind
box(b, -62.5, 62.5, 274, 624, OLD), box(b, -82.5, 82.5, 460, 540, OLD, alpha=.6)
box(b, -72.5, 72.5, 540, 624, NEW)
for x in (-82.5, 72.5):
    box(b, x, x + 10, 540, 624, NEW)
box(b, -22, 22, 572, 594, 'w'), box(b, -19.5, 19.5, 575.8, 590.2, '#6fae75')
for x in (-32, 32):
    for z in (477, 501, 525):
        b.add_patch(Circle((x, z), 3, fc='#333'))
for x, z in ((-32, 549), (32, 549), (-32, 573), (32, 573), (-23, 605), (23, 605), (-23, 618), (23, 618)):
    b.add_patch(Circle((x, z), 3, fc='#b3261e'))
b.text(0, 440, 'Z plate', ha='center'), b.text(0, 508, 'X roller box', ha='center')
b.text(0, 632, 'red = 8 new or longer M6, black = 6 as now', ha='center', fontsize=9)
b.set(xlim=(-110, 110), ylim=(260, 650), title='From behind', xlabel='X from the spindle centre')
for a in (s, b):
    a.set_aspect('equal'), a.spines[['top', 'right']].set_visible(False)
fig.suptitle('Proposal: hold the Z plate up to its top edge (orange = new). Tool movement in Y at 200 N, top of travel:\n'
             '31 to 65 µm now, 7 to 21 µm with both changes. Not modelled in Fusion; to scale, mm.', fontsize=11)
fig.tight_layout()
fig.savefig(OUT, dpi=110)
