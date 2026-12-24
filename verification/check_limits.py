"""Checks for the distribution of individual limits of the lifespan.   python check_limits.py  (less than one minute)"""
import numpy as np
from math import factorial
from scipy.stats import gamma, beta
from scipy.integrate import quad
rng = np.random.default_rng(0)
# 1. exponential population: limits Gamma(a+1, rate lam)
e = 0
for a in (.5, 1., 3., 8.):
    for t in (.3, 1., 4.): v = quad(lambda w: (1-t/w)**a*gamma.pdf(w, a+1), t, np.inf, epsabs=1e-13, epsrel=1e-12)[0]; e = max(e, abs(v-np.exp(-t)))
print('exponential population as a mixture of bounded lifetimes: %.1e' % e)
# 2. generalized Pareto population with endpoint 1 and exponent A: limits Beta(a+1, A-a)
e = 0
for a, A in ((1., 5.), (2.5, 4.), (3., 10.)):
    for t in (.1, .4, .8): v = quad(lambda w: (1-t/w)**a*beta.pdf(w, a+1, A-a), t, 1, epsabs=1e-13)[0]; e = max(e, abs(v-(1-t)**A))
print('generalized Pareto population: %.1e' % e)
# 3. inversion formula for integer a = k: P(limit > x) = sum_j (-x)^j S^(j)(x)/j!, exponential and gamma-Gompertz-type populations S = (1+x/c)^-d
e = 0
for k in (1, 2, 5):
    for x in (.5, 2., 6.): e = max(e, abs(sum(x**j/factorial(j) for j in range(k+1))*np.exp(-x)-gamma.sf(x, k+1)))
print('inversion formula, exponential: %.1e' % e)
def lower(k, x, c, d): out = 0.; p = 1.; u = x/(c+x); S = (1+x/c)**-d; return S*sum(np.prod([(d+i)/(i+1) for i in range(j)])*u**j for j in range(k+1))
c, d = 5., 4.
for k in (1, 3):

    g = lambda w: lower(k, w, c, d); t = 1.7; W = np.linspace(t, 4000, 4_000_001); dens = -np.gradient(g(W), W); y = (1-t/W)**k*dens; v = ((y[1:]+y[:-1])/2*np.diff(W)).sum(); print('Lomax population, k=%d: mixture %.6f, population %.6f' % (k, v, (1+t/c)**-d))
# 4. lower bound for heterogeneous shapes: individual exponents a >= 1 and random limits; share P(limit > x) >= S(x) + x f(x)
m = -1.
for _ in range(300):
    r = rng.integers(1, 6); a = rng.uniform(1, 9, r); w = rng.uniform(.2, 5, r); p = rng.dirichlet(np.ones(r)); x = np.linspace(.01, 5, 500)[:, None]; b = np.maximum(1-x/w, 0); S = (p*b**a).sum(1); f = (p*a/w*np.where(b > 0, b, 0)**(a-1)*(x < w)).sum(1); m = max(m, (S+x[:, 0]*f-(p*(w > x)).sum(1)).max())
print('lower bound, 300 random mixtures: largest violation %.1e' % m)
