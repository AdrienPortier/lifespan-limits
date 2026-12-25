"""Lower bound P(Omega_a > x), 0 < a < 1, for a Gompertz population S(t) = exp(-m0/th (e^{th t}-1)).
G''(w) = int_0^oo v^{-a} S''(w+v) dv, nu(dw) = sin(pi a)/(pi a) w^a G''(w) dw.  Checks: G'' >= 0, mass 1, reconstruction of S, mean (a+1)E[T].
python gompertz.py [values]"""
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
m0, th = .06, .1
S = lambda t: np.exp(-m0/th*np.expm1(th*t)); S2 = lambda t: ((m0*np.exp(th*t))**2-th*m0*np.exp(th*t))*S(t)
def grid(lo, hi, m, k=40):
    z, w = leggauss(k); e = np.linspace(lo, hi, m+1); h = np.diff(e)/2; c = (e[1:]+e[:-1])/2
    return (c[:, None]+h[:, None]*z).ravel(), (h[:, None]*w).ravel()
END = 60.
def G2(w, a):  # substitution v = r^{1/(1-a)}
    r, q = grid(0, END**(1-a), 60); v = r**(1/(1-a)); return (S2(np.asarray(w)[:, None]+v)*q).sum(1)/(1-a)
def nu(a):
    w, q = grid(0, END, 120); d = np.sin(np.pi*a)/(np.pi*a)*w**a*G2(w, a); return w, q*d, d
if __name__ == '__main__':
    t, q = grid(0, END, 100); ET = (S(t)*q).sum(); print('E[T] = %.4f' % ET)
    for a in (.25, .5, .6):
        w, p, d = nu(a); err = max(abs((p*np.maximum(1-u/w, 0)**a).sum()-S(u)) for u in (0, 2, 5, 10, 20, 25))
        print('a=%.2f  min density %.2e  mass %.6f  mean/((a+1)E[T]) %.6f  reconstruction error %.1e' % (a, d.min(), p.sum(), (p*w).sum()/((a+1)*ET), err))
        print('   x: S(x), P(Omega_a > x)', [(x, round(float(S(x)), 5), round(p[w > x].sum(), 5)) for x in (5, 10, 15, 20, 25, 30)])
    w, p, d = nu(.8); print('a=0.80 (outside the class, m0 < a th): min density %.2e' % d.min())
