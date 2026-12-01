#!/usr/bin/env python3
"""Numerical illustrations and sanity checks (not part of any proof).

1. Location of the single inflection of x -> G_alpha(x, log2/2) for several
   orders alpha in (alpha_c, 2), computed with 320-digit mpmath arithmetic from
   the closed form of C_n and the Riccati equation.  Shows how quickly the convex
   part shrinks as alpha -> 2.
2. Floating-point sanity checks of the main statements on grids and random
   instances: quotient concavity, one inflection after random averaging, the
   finite candidate rule against a brute-force grid, and the phase diagram of
   pure-channel extremality.
3. A numerical (not certified) value of the two-input maximum at alpha = 3/2,
   x = y = log2/2.

Pass criteria use declared tolerances (TOL below), so results are comparable
across platforms.  Exit status 0 means every check passed.
"""
import argparse
import json
import pathlib
import platform
import sys

import mpmath as mp
import numpy as np
from scipy.optimize import brentq, minimize

TOL = 1e-9
FAILURES = []
L = float(np.log(2))
ALPHA_C = (np.sqrt(13) - 1)/2


def check(cond, label):
    if not cond:
        FAILURES.append(label)
        print("FAIL:", label, file=sys.stderr)
    return bool(cond)


# ------------------------------------------------------------ float helpers
def hal(p, a):
    return np.log(p**a + (1-p)**a)/(1-a)


def psi(t, a):
    return hal((1-t)/2, a)


def A(t, a):
    return L - psi(t, a)


def C(z, n):
    s = np.sqrt(z)
    return 1.0 if z == 0 else n*s/np.tanh(n*np.arctanh(s))


def D(z, n):
    return C(z, n) + n*z


def dA(t, a):
    return a*t/D(t*t, a-1)


def E(t, a):
    return t*dA(t, a)/A(t, a)


def tinv(x, a):
    if x >= L:
        return 0.0
    if x <= 0:
        return 1.0
    return brentq(lambda t: psi(t, a) - x, 0.0, 1.0, xtol=1e-15)


def G(u, v, a):
    return psi(tinv(u, a)*tinv(v, a), a)


# ------------------------------------------------- 1. inflection locations
def inflection_table():
    mp.mp.dps = 320
    rows = []
    for a_str in ['1.35', '1.4', '1.5', '1.7', '1.9', '1.95', '1.98']:
        a = mp.mpf(a_str)
        n = a - 1

        def h(p):
            return mp.log(p**a + (1-p)**a)/(1-a)

        def psi_m(t):
            return h((1-t)/2)

        def Cw(w):              # C_n at z = 1 - w, written to avoid cancellation
            z = 1 - w
            s = mp.sqrt(z)
            X = mp.log((1+s)**2/w)/2        # artanh(sqrt z), since 1 - s = w/(1+s)
            return n*s*mp.coth(n*X)

        def Dw(w):
            return Cw(w) + n*(1-w)

        def dDw(w):             # D'(z) from the Riccati equation
            z = 1 - w
            c = Cw(w)
            return (w*c - c*c + n*n*z)/(2*z*w) + n

        v = mp.findroot(lambda t: psi_m(t) - mp.log(2)/2, mp.mpf('0.7'))
        c = v*v

        def Mprime(w):          # derivative in z of c D(z)/D(cz), z = 1 - w
            z = 1 - w
            wc = 1 - c*z
            return c*(dDw(w)/Dw(wc) - c*Dw(w)*dDw(wc)/Dw(wc)**2)

        # M' is strictly decreasing in z: positive for small z, negative near z = 1
        lo, hi = mp.mpf(-280), mp.mpf(0)          # log10(w)
        if not (Mprime(mp.mpf(10)**lo) < 0 and Mprime(mp.mpf('0.999')) > 0):
            check(False, 'inflection bracket at alpha=' + a_str)
            continue
        for _ in range(200):
            mid = (lo + hi)/2
            if Mprime(mp.mpf(10)**mid) < 0:
                lo = mid
            else:
                hi = mid
        w = mp.mpf(10)**((lo+hi)/2)
        t = mp.sqrt(1 - w)
        xstar = psi_m(t)/mp.log(2)
        rows.append({'alpha': a_str, 'one_minus_z_star': mp.nstr(w, 4),
                     'x_star_over_log2': mp.nstr(xstar, 4)})
    return rows


# ------------------------------------------------- 2. sanity checks
def quotient_concavity_grid():
    worst = -np.inf
    for a in [1.31, 1.4, 1.5, 1.7, 1.9]:
        n = a - 1
        zs = np.linspace(0.01, 0.99, 197)
        for c in [0.05, 0.3, 0.6, 0.9]:
            R = np.array([D(z, n)/D(c*z, n) for z in zs])
            second = R[2:] - 2*R[1:-1] + R[:-2]
            worst = max(worst, second.max())
    check(worst < 0, 'quotient concavity grid')
    return float(worst)


def random_mixtures(seed=1, trials=60):
    rng = np.random.default_rng(seed)
    bad = 0
    for _ in range(trials):
        a = rng.uniform(ALPHA_C + 0.02, 1.9)
        k = rng.integers(1, 5)
        vs = rng.uniform(0.05, 0.95, size=k)
        ws = rng.dirichlet(np.ones(k))
        xs = np.linspace(0.02*L, 0.98*L, 161)
        ts = [tinv(x, a) for x in xs]
        F = np.array([sum(w*psi(v*t, a) for v, w in zip(vs, ws)) for t in ts])
        d2 = F[2:] - 2*F[1:-1] + F[:-2]
        s = np.sign(d2[np.abs(d2) > 1e-13])
        changes = int(np.sum(s[1:] != s[:-1]))
        if changes > 1:
            bad += 1
    check(bad == 0, 'random mixtures have at most one curvature change on the grid')
    return {'trials': trials, 'violations': bad}


def lower_by_candidates(x, y, a):
    b1, b2 = tinv(x, a), tinv(y, a)
    K = lambda s, t: A(s*t, a)/(A(s, a)*A(t, a))
    vals = [1/L, K(b1, b2)]
    for P, lo in [(b2, b1), (b1, b2)]:
        g = lambda s: E(P*s, a) - E(s, a)
        ss = np.linspace(lo + 1e-12, 1 - 1e-9, 2000)
        gv = np.array([g(s) for s in ss])
        idx = np.where(gv[:-1]*gv[1:] < 0)[0]
        for i in idx:
            r = brentq(g, ss[i], ss[i+1])
            vals.append(K(r, P) if P == b2 else K(P, r))
    g = lambda s: E(s*s, a) - E(s, a)
    ss = np.linspace(max(b1, b2) + 1e-12, 1 - 1e-9, 2000)
    gv = np.array([g(s) for s in ss])
    for i in np.where(gv[:-1]*gv[1:] < 0)[0]:
        r = brentq(g, ss[i], ss[i+1])
        vals.append(K(r, r))
    return L - (L-x)*(L-y)*max(vals)


def lower_by_grid(x, y, a, m=301):
    b1, b2 = tinv(x, a), tinv(y, a)
    T1, T2 = np.linspace(b1, 1, m), np.linspace(b2, 1, m)
    best = max(A(s*t, a)/(A(s, a)*A(t, a)) for s in T1 for t in T2)
    return L - (L-x)*(L-y)*best


def candidate_rule_vs_grid():
    worst = 0.0
    for a in [1.35, 1.5, 1.8]:
        for (x, y) in [(0.5*L, 0.5*L), (0.3*L, 0.7*L), (0.8*L, 0.2*L), (0.15*L, 0.15*L)]:
            c = lower_by_candidates(x, y, a)
            g = lower_by_grid(x, y, a)
            worst = max(worst, (c - g)/L)          # candidate value must not exceed grid value
            check(c <= g + 1e-12 and g - c < 1e-4, 'candidate rule vs grid a=%g' % a)
    return worst


def upper_value(x, y, a):
    Q = lambda u, v: (u + v - G(u, v, a))/(u*v)
    U = np.linspace(x, L, 121)
    V = np.linspace(y, L, 121)
    grid = np.array([[Q(u, v) for v in V] for u in U])
    i, j = np.unravel_index(grid.argmin(), grid.shape)
    res = minimize(lambda p: Q(min(max(p[0], x), L), min(max(p[1], y), L)), [U[i], V[j]],
                   method='Nelder-Mead', options={'xatol': 1e-13, 'fatol': 1e-16, 'maxiter': 4000})
    q = min(res.fun, grid.min())
    u = min(max(res.x[0], x), L)
    v = min(max(res.x[1], y), L)
    return x + y - x*y*q, (u, v)


def phase_diagram_checks():
    out = {}
    x = y = 0.5*L
    bec = x + y - x*y/L
    for a in [1.2, 1.35, 1.6, 1.9, 2.5, 3.0]:
        bsc = G(x, y, a)
        lo = lower_by_candidates(x, y, a) if ALPHA_C < a < 2 else min(bsc, bec)
        up, _ = upper_value(x, y, a)
        out[str(a)] = {'min_over_L': lo/L, 'max_over_L': up/L, 'BSC_over_L': bsc/L,
                       'BEC_over_L': bec/L}
    # (alpha_c, 2 log 2]: max equals BEC for every input; at inputs in the concave
    # region of the kernel the minimum lies strictly below both pure values
    r = out['1.35']
    check(abs(r['max_over_L'] - r['BEC_over_L']) < 1e-7, 'max = BEC at 1.35, x=y=L/2')
    a, xx = 1.35, 0.9*L
    lo = lower_by_candidates(xx, xx, a)
    pure = min(G(xx, xx, a), 2*xx - xx*xx/L)
    out['1.35_x_eq_y_0.9log2'] = {'min_over_L': lo/L, 'min_pure_over_L': pure/L}
    check(lo < pure - 1e-9, 'min strictly below both pure values at 1.35, x=y=0.9L')
    # (2 log 2, 2): at inputs in the convex region the maximum exceeds both pure values
    a, xx = 1.6, 0.1*L
    up, _ = upper_value(xx, xx, a)
    pure = max(G(xx, xx, a), 2*xx - xx*xx/L)
    out['1.6_x_eq_y_0.1log2'] = {'max_over_L': up/L, 'max_pure_over_L': pure/L}
    check(up > pure + 1e-9, 'max strictly above both pure values at 1.6, x=y=0.1L')
    # alpha = 1.9, x = y = L/2: the minimum is a genuine mixture strictly below BEC
    r = out['1.9']
    check(r['min_over_L'] < r['BEC_over_L'] - 1e-9, 'min below BEC at 1.9, x=y=L/2')
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', default=None)
    args = ap.parse_args()
    up, arg = upper_value(0.5*L, 0.5*L, 1.5)
    check(up/L > 0.751193096823, 'numerical maximum not below certified witness')
    result = {
        'tolerance': TOL,
        'alpha_c': float(ALPHA_C), 'two_log_2': 2*L,
        'inflection_of_G_at_y_half_log2': inflection_table(),
        'quotient_concavity_max_second_difference': quotient_concavity_grid(),
        'random_mixtures': random_mixtures(),
        'candidate_rule_vs_grid_worst_excess': candidate_rule_vs_grid(),
        'phase_diagram_x_eq_y_half_log2': phase_diagram_checks(),
        'numerical_maximum_alpha_3_2': {'value_over_L': round(up/L, 9),
                                        'optimiser_over_L': [round(arg[0]/L, 6), round(arg[1]/L, 6)],
                                        'certified': False},
        'environment': {'python': platform.python_version(), 'numpy': np.__version__,
                        'mpmath': mp.__version__},
    }
    result['status'] = 'PASS' if not FAILURES else 'FAIL'
    result['failures'] = FAILURES
    text = json.dumps(result, indent=2)
    print(text)
    if args.output:
        pathlib.Path(args.output).write_text(text + '\n')
    return 0 if not FAILURES else 1


if __name__ == '__main__':
    sys.exit(main())
