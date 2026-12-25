"""Coordinates of the figure for the Gompertz population.   python make_figure_gompertz.py"""
import numpy as np
from gompertz import nu, S
x = np.arange(0, 30.01, .5); f = lambda y: ' '.join('(%g,%.5f)' % z for z in zip(x, y))
print('S', f(S(x)))
for a in (.25, .5):
    w, p, d = nu(a); print(a, f([p[w > u].sum() for u in x]))
