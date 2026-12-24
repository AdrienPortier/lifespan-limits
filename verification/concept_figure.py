"""Figure of the README that explains the model: every person has a finite limit, the population has none.

Population after a threshold age with constant force of mortality 0.7 per year, S(t) = exp(-0.7 t), and individual
survival functions (1 - t/Omega)_+ (exponent a = 1). By Theorem 1.1(ii) the limits Omega are gamma with shape 2 and
rate 0.7, and a lifetime is Omega times an independent uniform variable.
Usage: python concept_figure.py [output folder]   (default: ../assets)
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.size': 13, 'text.usetex': True,
                     'text.latex.preamble': r'\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath}'})
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
INK, GREY, BLUE = '#1f2328', '#8c959f', '#1f6feb'
LAM, N = 0.7, 25

rng = np.random.default_rng(7)
omega = np.sort(rng.gamma(shape=2.0, scale=1 / LAM, size=N))     # limits, gamma(2, 0.7)
T = omega * rng.uniform(size=N)                                   # lifetimes: P(T > t | Omega) = (1 - t/Omega)_+

fig, (ax, bx) = plt.subplots(2, 1, figsize=(10.6, 10.4))
for i in range(N):
    ax.plot([0, T[i]], [i, i], color=INK, lw=1.6, solid_capstyle='butt')
    ax.plot([T[i], omega[i]], [i, i], color=GREY, lw=1.1, ls=(0, (1.5, 1.8)))
    ax.plot(T[i], i, 'o', color=INK, ms=4.5)
    ax.plot(omega[i], i, marker='|', color=BLUE, ms=11, mew=2)
ax.plot([], [], color=INK, lw=1.6, label='alive')
ax.plot([], [], 'o', color=INK, ms=4.5, label='death (observed)')
ax.plot([], [], color=GREY, lw=1.1, ls=(0, (1.5, 1.8)), label='time left before the limit')
ax.plot([], [], marker='|', color=BLUE, ms=11, mew=2, ls='none', label=r'limit $\Omega$ (never observed)')
ax.set_xlim(0, 9); ax.set_ylim(-1, N + 4.2)
ax.set_yticks([]); ax.set_xlabel('years after the threshold age')
ax.spines[['top', 'right', 'left']].set_visible(False)
ax.legend(loc='upper right', frameon=False, fontsize=12, ncol=2)
ax.set_title(r'(a) 25 persons, sorted by their limit', loc='left', fontsize=14)

t = np.linspace(0, 9, 600)
for w in omega:
    bx.plot(t, np.clip(1 - t / w, 0, None), color=GREY, lw=0.9)
    bx.plot(w, 0, marker='|', color=BLUE, ms=9, mew=1.6, clip_on=False, zorder=4)
bx.plot([], [], color=GREY, lw=0.9, label=r'person with limit $\Omega$: $\;1-t/\Omega$ until $\Omega$')
bx.plot(t, np.exp(-LAM * t), color=INK, lw=2.6, label=r'population: $S(t)=e^{-0.7t}$, never $0$')
bx.set_xlim(0, 9); bx.set_ylim(0, 1.18)
bx.set_xlabel('years after the threshold age'); bx.set_ylabel('probability of being alive')
bx.spines[['top', 'right']].set_visible(False)
bx.legend(loc='upper right', frameon=False, fontsize=12)
bx.set_title(r'(b) The population curve is the average of the individual ones', loc='left', fontsize=14)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'lifespan-model.png'), dpi=150, facecolor='white')
print('wrote', os.path.join(OUT, 'lifespan-model.png'))
