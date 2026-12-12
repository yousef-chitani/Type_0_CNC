"""Sketch for the owner: 245 against 265 tall side bellows, to scale (sizes read from Type_0_v6, 12 Dec 2026).
Writes docs/sketches/v6-bellows-245-vs-265.png. View along Y, right side of the machine."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R

fig, axs = plt.subplots(1, 4, figsize=(13, 7.2), gridspec_kw={'width_ratios': [1, 1.5, 1, 1.5]})


def draw(ax, tall, zoom):
    top = 270 + tall
    for x, z, w, h, c in ((316.8, 207, 5, 63, '#9db8d2'), (325, 520, 20, 40, '#b9bcc0'), (333, 560, 4, 40, '#e2e2e2')):
        ax.add_patch(R((x, z), w, h, fc=c, ec='#333', lw=.8))
    ax.add_patch(R((310, 270), 15, tall, fc='#30343a', ec='k'))
    if top < 520:
        ax.add_patch(R((310, 510), 15, 10, fc='none', ec='#d4351c', lw=2, ls='--'))
    else:
        ax.add_patch(R((310, 520), 15, 15, fc='#1d8a4e', ec='k'))
    ax.set_aspect('equal')
    ax.set_xlim(302, 352) if zoom else ax.set_xlim(285, 352)
    ax.set_ylim(494, 562) if zoom else ax.set_ylim(225, 590)
    ax.set_xticks([]), ax.set_yticks([])
    if not zoom:
        ax.text(307, 395, 'bellows %d tall,\nfolds 15 deep' % tall, rotation=90, ha='right', va='center', fontsize=10)
        ax.text(315, 240, 'tub\nside', ha='right', va='center', fontsize=9)
        ax.text(307, 270, 'Z 270', ha='right', va='center', fontsize=9)
        ax.set_title('%d tall: £%s each' % (tall, {245: '8.62', 265: '8.90'}[tall]), fontsize=13, weight='bold')
        return
    ax.text(335, 530, '2040\ntop rail', ha='center', va='center', fontsize=9)
    if top < 520:
        ax.text(327, 512, '5 to 10 mm open\n(needs a strip)', color='#d4351c', fontsize=11, va='center')
    else:
        ax.text(317.5, 527.5, '15\nlap', color='w', ha='center', va='center', fontsize=10)
        ax.text(327, 512, 'laps the rail,\nfixes to its face', color='#1d8a4e', fontsize=11, va='center')
    ax.set_title('top edge, enlarged', fontsize=11)


for i, t in enumerate((245, 265)):
    draw(axs[2 * i], t, False)
    draw(axs[2 * i + 1], t, True)
fig.suptitle('Side bellows: 245 stops short of the rail, 265 laps it. Both stand on the tub edge at Z 270.', fontsize=14)
fig.text(.5, .03, "Looking along Y, machine inside is on the left. The 245 size's own photo says 240, so its gap is 5 or 10 mm. "
         'Prices inc VAT, AliExpress, 12 Dec 2026.', ha='center', fontsize=10)
fig.savefig('docs/sketches/v6-bellows-245-vs-265.png', dpi=110, bbox_inches='tight')
