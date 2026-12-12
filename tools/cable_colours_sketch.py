"""Cable colours for the owner's approval, on a plan view of Type_0_v6 (route points from docs/v6-cable-schedule.md).
Writes docs/sketches/v6-cable-colours.png. Routes are schematic, not the modelled runs."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R

C = [('Brown: 230 V mains', '#7a4a22'), ('Red: VFD to spindle', '#d62828'), ('Orange: motors and 48 V', '#f58a07'),
     ('Dark blue: 24 V', '#16338f'), ('Yellow: e-stop and door', '#f2d100'), ('Green: earth', '#2a9d3f'),
     ('Violet: encoders and sensors', '#8b3fc4'), ('Grey: data (network, USB, HDMI)', '#8d939a'),
     ('Light blue: water and coolant', '#54c1f0'), ('White: air', '#ffffff')]
c = {k.split(':')[0]: v for k, v in C}
fig, (ax, lg) = plt.subplots(1, 2, figsize=(14, 8.2), gridspec_kw={'width_ratios': [2.5, 1]})
for x, y, w, h, f, t, tx, ty in (
        (-345, -100, 690, 910, '#f4f6f8', '', 0, 0), (345, -100, 450, 910, '#e9edf1', '', 0, 0),
        (-325, 556, 720, 120, '#d5dae0', 'gantry', 130, 616), (-275, 401, 80, 80, '#c3cad2', 'spindle', -235, 441),
        (367, 630, 140, 125, '#fff', 'VFD', 437, 725), (367, 325, 50, 215, '#fff', '48 V\nPSU', 392, 432),
        (367, 160, 78, 140, '#fff', '4 motor\ndrives', 406, 230), (367, -40, 50, 110, '#fff', 'Mesa', 392, 15),
        (575, -50, 170, 820, '#dfe5ea', 'plug plate', 705, 360), (345, -144, 436, 40, '#fff', 'control panel and monitor', 563, -124),
        (-395, -20, 60, 146, '#c3cad2', 'Y1\nmotor', -365, 50), (290, -20, 50, 146, '#c3cad2', 'Y2\nmotor', 315, 50),
        (500, 566, 60, 100, '#c3cad2', 'X\nmotor', 530, 616), (430, 780, 320, 28, '#fff', 'air panel', 640, 794)):
    ax.add_patch(R((x, y), w, h, fc=f, ec='#59636e', lw=1))
    ax.text(tx, ty, t, ha='center', va='center', fontsize=9, rotation=90 if t == 'plug plate' else 0)


def run(col, *pts):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color='#333', lw=5.4, solid_joinstyle='round', zorder=4)
    ax.plot(xs, ys, color=c[col], lw=3.8, solid_joinstyle='round', zorder=5)


run('Red', (507, 695), (660, 695), (660, 690), (470, 690), (470, 704), (-285, 704), (-285, 470), (-260, 470))
run('Orange', (445, 260), (625, 260), (625, 540), (530, 540), (530, 566))
run('Orange', (445, 170), (625, 170), (625, -62), (-365, -62), (-365, -20))
run('Violet', (417, 40), (560, 40), (560, 526), (455, 526), (455, 718), (-270, 718), (-270, 690), (-200, 690))
run('Light blue', (830, 742), (-300, 742), (-300, 450), (-275, 450))
run('White', (500, 780), (500, 756), (-315, 756), (-315, 430), (-275, 430))
run('Brown', (830, 435), (660, 435), (480, 435), (480, 600), (450, 600), (450, 630))
run('Dark blue', (417, 10), (540, 10), (540, 80), (445, 80), (445, 160))
run('Yellow', (417, -10), (600, -10), (600, -104))
run('Grey', (417, -28), (480, -28), (480, -104))
run('Green', (367, 570), (350, 570), (350, 520), (-340, 520))
ax.set_xlim(-440, 850), ax.set_ylim(-170, 840), ax.set_aspect('equal'), ax.axis('off')
ax.text(-330, 785, 'machine, seen from above', fontsize=11, color='#59636e')
ax.text(570, 820, 'right-hand bay', fontsize=11, color='#59636e', ha='center')
ax.set_title('Cable colours for the model (routes are only indicative)', fontsize=14, weight='bold')
lg.axis('off'), lg.set_xlim(0, 10), lg.set_ylim(0, 11)
for i, (t, v) in enumerate(C):
    lg.add_patch(R((0, 9.9 - i), 1.3, .6, fc=v, ec='#333'))
    lg.text(1.7, 10.2 - i, t, va='center', fontsize=12)
fig.tight_layout()
fig.savefig('docs/sketches/v6-cable-colours.png', dpi=100)
