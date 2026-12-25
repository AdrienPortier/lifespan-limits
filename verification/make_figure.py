"""Values for the figure of the article.   python figure.py  (prints the TikZ code)"""
import sys, numpy as np
from scipy.stats import gamma, beta
lam = .7; x = np.linspace(0, 14, 71); y = np.linspace(0, 20, 81); tau, A = 20., 10.; pts = lambda x, y: ' '.join('(%.4g,%.5f)' % z for z in zip(x, y))
print({a: (round((a+1)/lam, 2), round(gamma.sf(10, a+1, scale=1/lam), 4)) for a in (1, 3, 8)}, 'survivors', np.exp(-7), {a: round(tau*(a+1)/(A+1), 2) for a in (1, 3, 6)}, 'mean lifetime', tau/(A+1), file=sys.stderr)
C = ('seriesone', 'seriestwo', 'seriesthree')
print(r'''\begin{tikzpicture}
\begin{axis}[illustration, name=left, width=7.6cm, height=6.8cm, title={Population without limit}, xlabel={years $x$ after the threshold}, xmin=0, xmax=14, ymin=0, ymax=1, legend style={at={(0.5,-0.24)}, anchor=north, legend columns=4}]
\addplot[reference] coordinates {%s};
%s
\legend{$S(x)$, $a=1$, $a=3$, $a=8$}
\end{axis}
\begin{axis}[illustration, at={(left.outer east)}, anchor=outer west, xshift=2mm, width=7.6cm, height=6.8cm, title={Population with the limit $20$}, xlabel={years $x$ after the threshold}, xmin=0, xmax=20, ymin=0, ymax=1, legend style={at={(0.5,-0.24)}, anchor=north, legend columns=4}]
\addplot[reference] coordinates {%s};
%s
\legend{$S(x)$, $a=1$, $a=3$, $a=6$}
\end{axis}
\end{tikzpicture}''' % (pts(x, np.exp(-lam*x)), '\n'.join(r'\addplot[%s, series] coordinates {%s};' % (c, pts(x, gamma.sf(x, a+1, scale=1/lam))) for c, a in zip(C, (1, 3, 8))), pts(y, (1-y/tau)**A), '\n'.join(r'\addplot[%s, series] coordinates {%s};' % (c, pts(y, beta.sf(y/tau, a+1, A-a))) for c, a in zip(C, (1, 3, 6)))))
