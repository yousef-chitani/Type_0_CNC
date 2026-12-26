"""Weighted matrix for the final v7: v7C, v7G and the final design with 14 sliding or 10 fixed tools. Seconds to run.

    python -X utf8 tools/v7_matrix.py

Weights: the middle of Claude's and Gemini's, agreed by both on 26 Dec 2026. Scores 0 to 10 (Gemini's 0 to 5 doubled), the mean of both sides.
Stiffness is not judged but taken from tools/twin/v7_final.py: 5 = v6.1 (67.7 um), one point per 4 um.
Then the weights are varied at random, and the scores too, to see how often each design wins."""
import numpy as np
NAMES = ('v7C', 'v7G', 'final, 14 sliding', 'final, 10 fixed, open')
UM = np.array([70.0, 62.0, 55.5, 55.5])          # v7G: middle of 55 (as its plan wants it) and 69 (as its script draws it); final: between 12 and 15 mm tram plate
W = {'Stiffness at the tool': 20, 'Accuracy and tram': 15, 'Tools': 10, 'Drive force and speed': 6, 'Damping and ringing': 8,
     'Sureness of price': 12.5, 'How proven': 9, 'Building at home': 7.5, 'Cleaning and servicing': 6, 'Safety and electronics': 6}
CLAUDE = [None, (6, 6, 6, 5.5), (8, 3, 8, 5), (7, 6, 7, 7), (5, 6, 5, 5), (8, 4, 7.5, 7.5), (8, 3, 6.5, 5), (6, 7, 5.5, 6), (6, 7, 6, 5.5), (8, 5, 8, 8)]
GEMINI = [None, (3, 4, 3.5, 3.5), (4, 2, 4.5, 2.5), (4, 3, 4, 4), (4, 4, 4, 4), (4, 2, 3.5, 4.5), (4, 1, 3.5, 3), (3, 3, 3, 3), (2, 4, 2.5, 3), (4, 3, 4, 4)]


def main():
    w = np.array(list(W.values())); st = np.clip(5 + (67.7 - UM) / 4, 0, 10); assert w.sum() == 100
    c, g = (np.array([st] + [np.array(r) * k for r in s[1:]]) for s, k in ((CLAUDE, 1), (GEMINI, 2))); S = (c + g) / 2
    print('%-24s %6s' % ('', 'weight'), ''.join('%23s' % n for n in NAMES))
    for n, q, r in zip(W, w, S): print('%-24s %6.1f' % (n, q), ''.join('%23.1f' % x for x in r))
    for n, q in (('Total, both', S), ("with Claude's scores", c), ("with Gemini's scores", g)): print('%-31s' % n, ''.join('%23.2f' % x for x in w @ q / 100))
    r = np.random.default_rng(1); N = 20000
    print('\nHow often each one wins, %d draws' % N)
    for what, d, noise in (('weights 0.5 to 1.5 times', w * r.uniform(.5, 1.5, (N, 10)), 0), ('any weights at all', r.dirichlet(np.ones(10), N), 0), ('weights 0.5 to 1.5, scores +-1.5', w * r.uniform(.5, 1.5, (N, 10)), 1.5)):
        T = np.einsum('nk,nkj->nj', d, S + r.uniform(-noise, noise, (N, 10, 4))); win = np.bincount(T.argmax(1), minlength=4) / N * 100
        print('%-33s' % what, ''.join('%21.0f %%' % x for x in win), '   final 14 over v7C: %.0f %%, over v7G: %.0f %%' % (100 * (T[:, 2] > T[:, 0]).mean(), 100 * (T[:, 2] > T[:, 1]).mean()))


if __name__ == '__main__': main()
