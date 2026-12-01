#!/usr/bin/env python3
"""Certificate checks for "Extremal channels for Cachin-Renyi information combining".

Part A (exact, SymPy): the differentiated Riccati identities (R2) and (R3), the
Taylor coefficients of C_n through degree three, the algebraic remainder in the
quotient-concavity lemma, the closed form of D_n at order 3/2, and the small-bias
expansion used in the erasure threshold.

Part B (outward interval arithmetic, mpmath.iv): at order alpha = 3/2 and input
entropies x = y = log(2)/2,
  * the explicit witness constructions of Section 9 and the strict ordering
    lower witness < pure erasure < pure symmetric < upper witness;
  * the exact two-input minimum, obtained from the finite candidate rule
    (Theorem 2.3): every candidate value is enclosed, the roots of the two
    scalar candidate equations are enclosed by sign-certified bisection, and the
    largest candidate is separated from the others.

The analytic theorems are proved in the manuscript; this script checks only the
displayed identities and numbers. It uses explicit checks (no assert), so it
also fails correctly under `python -O`. Exit status 0 means every check passed.
"""
from fractions import Fraction
import argparse
import json
import pathlib
import platform
import sys

import mpmath
import sympy as sp
from mpmath import iv

FAILURES = []


def check(cond, label):
    if not cond:
        FAILURES.append(label)
        print("FAIL:", label, file=sys.stderr)
    return bool(cond)


# ---------------------------------------------------------------- Part A
def symbolic_checks():
    z, n = sp.symbols('z n')
    C = sp.Function('C')(z)
    R = 2*z*(1-z)*sp.diff(C, z) - (1-z)*C + C*C - n*n*z
    R2 = 2*z*(1-z)*sp.diff(C, z, 3) - (-3+7*z-2*C)*sp.diff(C, z, 2) \
        - 2*sp.diff(C, z)*(1-sp.diff(C, z))
    R3 = 2*z*(1-z)*sp.diff(C, z, 4) - (-5+11*z-2*C)*sp.diff(C, z, 3) \
        - (9-6*sp.diff(C, z))*sp.diff(C, z, 2)
    out = {}
    out['R2_is_second_derivative_of_Riccati'] = check(
        sp.simplify(sp.diff(R, z, 2) - R2) == 0, 'R2 identity')
    out['R3_is_derivative_of_R2'] = check(
        sp.simplify(sp.diff(R2, z) - R3) == 0, 'R3 identity')
    coeffs = [sp.Integer(1), (n*n-1)/3, -(n*n-1)*(n*n-4)/45,
              (n*n-1)*(n*n-4)*(2*n*n-11)/945]
    cs = sum(coeffs[k]*z**k for k in range(4))
    series_R = sp.expand(2*z*(1-z)*sp.diff(cs, z) - (1-z)*cs + cs*cs - n*n*z)
    out['Taylor_coefficients_degree_3'] = check(
        all(sp.simplify(series_R.coeff(z, k)) == 0 for k in range(4)), 'Taylor coefficients')
    d0 = sp.simplify(sp.diff(cs + n*z, z).subs(z, 0) - (n*n+3*n-1)/3)
    out['D_prime_at_zero'] = check(d0 == 0, "D'(0) formula")
    c, b = sp.symbols('c b')
    remainder = (1-c*c) - c*(c+2)*(1-c)*b/(1+c*b)
    out['quotient_lemma_remainder'] = check(
        sp.simplify(remainder - (1-c)*(1+c-c*b)/(1+c*b)) == 0, 'quotient remainder')
    # order 3/2: D(z) = (1+z+sqrt(1-z))/2 solves the Riccati equation for C = D - z/2
    zz = sp.symbols('zz', positive=True)
    D32 = (1 + zz + sp.sqrt(1-zz))/2
    C32 = D32 - zz/2
    ric = 2*zz*(1-zz)*sp.diff(C32, zz) - (1-zz)*C32 + C32**2 - sp.Rational(1, 4)*zz
    out['order_3_2_closed_form_D'] = check(sp.simplify(ric) == 0 and D32.subs(zz, 0) == 1,
                                           'closed form at alpha=3/2')
    # small-bias expansion A(t) = alpha t^2/2 - alpha(alpha^2+alpha-3) t^4/12 + O(t^6)
    t, a = sp.symbols('t alpha', positive=True)
    A = sp.log(((1+t)**a + (1-t)**a)/2)/(a-1)
    ser = sp.series(A, t, 0, 6).removeO()
    out['A_series'] = check(
        sp.simplify(ser.coeff(t, 2) - a/2) == 0
        and sp.simplify(ser.coeff(t, 4) + a*(a*a+a-3)/12) == 0, 'A(t) series')
    Lsym = sp.log(2)
    diff_ser = sp.series(ser**2/Lsym - ser.subs(t, t*t), t, 0, 5).removeO()
    out['erasure_threshold_expansion'] = check(
        sp.simplify(diff_ser.coeff(t, 4) - a*(a-2*Lsym)/(4*Lsym)) == 0,
        'erasure expansion coefficient')
    return out


# ---------------------------------------------------------------- Part B
iv.dps = 70
L = iv.ln(2)
ALPHA = Fraction(3, 2)


def rational(f):
    return iv.mpf(f.numerator)/f.denominator


def h(p):
    """Binary Renyi entropy of order 3/2 (natural logarithm)."""
    return -2*iv.ln(p*iv.sqrt(p) + (1-p)*iv.sqrt(1-p))


def psi(t):
    return h((1-t)/2)


def A(t):
    return L - psi(t)


def E(t):
    """Elasticity t A'(t)/A(t); at order 3/2, A'(t) = 3t/(1+t^2+sqrt(1-t^2))."""
    dA = 3*t/(1 + t*t + iv.sqrt(1 - t*t))
    return t*dA/A(t)


def K(s, t):
    return A(s*t)/(A(s)*A(t))


def ends(x, digits=16):
    """Decimal strings of the two endpoints of an interval (rounded to nearest)."""
    return [mpmath.nstr(mpmath.mp.make_mpf(x._mpi_[0]), digits),
            mpmath.nstr(mpmath.mp.make_mpf(x._mpi_[1]), digits)]


def witnesses():
    out = {}
    aL = h(iv.mpf(1)/16)
    gL = h(2*(iv.mpf(1)/16)*(1-iv.mpf(1)/16))
    lower = (L - (L/2)**2*(L-gL)/(L-aL)**2)/L
    aU = h(iv.mpf(1)/5)
    gU = h(2*(iv.mpf(1)/5)*(1-iv.mpf(1)/5))
    upper = (L - (L/2)**2*(2*aU-gU)/(aU*aU))/L
    noisy = L/(2*aU)
    out['upper_witness_noisy_probability'] = ends(noisy, 12)
    check(iv.mpf('0.79880').b < noisy.a and noisy.b < iv.mpf('0.79881').a, 'noisy probability 0.7988')
    check((aL/L).b < iv.mpf('0.5').a, 'a_- < L/2')
    check((aU/L).a > iv.mpf('0.5').b, 'a_+ > L/2')
    # crossover p0 of the binary symmetric channel with entropy L/2
    p0, p1 = Fraction(0), Fraction(1, 2)
    for _ in range(120):
        pm = (p0 + p1)/2
        v = h(rational(pm))
        if v.b < L.a/2:
            p0 = pm
        elif v.a > L.b/2:
            p1 = pm
        else:
            check(False, 'interval precision in p0 bisection')
            break
    piv = iv.mpf([rational(p0).a, rational(p1).b])
    bsc = h(2*piv*(1-piv))/L
    bec = iv.mpf(3)/4
    check(lower.b < bec.a, 'lower witness < BEC')
    check(bec.b < bsc.a, 'BEC < BSC')
    check(bsc.b < upper.a, 'BSC < upper witness')
    reported = {
        'lower_witness': ('0.748294215378', '0.748294215379', lower),
        'BSC_at_half_entropy': ('0.750395924252', '0.750395924253', bsc),
        'upper_witness': ('0.751193096821', '0.751193096823', upper),
        'lower_component_entropy': ('0.230083867753', '0.230083867755', aL/L),
        'upper_component_entropy': ('0.625934281777', '0.625934281779', aU/L),
    }
    for key, (lo, hi, val) in reported.items():
        check(iv.mpf(lo).b < val.a and val.b < iv.mpf(hi).a, 'enclosure ' + key)
        out[key] = [lo, hi]
    return out, (p0, p1)


def enclose_root(g, lo, hi, steps=110):
    """Sign-certified bisection: g(lo) > 0 > g(hi) must be certified."""
    glo, ghi = g(rational(lo)), g(rational(hi))
    if not check(glo.a > 0 and ghi.b < 0, 'root bracket signs'):
        return None
    for _ in range(steps):
        mid = (lo + hi)/2
        gm = g(rational(mid))
        if gm.a > 0:
            lo = mid
        elif gm.b < 0:
            hi = mid
        else:
            break
    return lo, hi


def scan_bracket(g, lo, hi, pieces=400):
    """Find the unique certified sign change of g on (lo, hi) by a rational scan."""
    pts = [lo + (hi - lo)*Fraction(k, pieces) for k in range(1, pieces)]
    signs = []
    for p in pts:
        v = g(rational(p))
        signs.append(1 if v.a > 0 else (-1 if v.b < 0 else 0))
    changes = [i for i in range(len(pts)-1) if signs[i] == 1 and signs[i+1] == -1]
    ok = check(0 not in signs and len(changes) == 1
               and signs == sorted(signs, reverse=True), 'single certified sign change')
    if not ok or not changes:
        return None
    i = changes[0]
    return pts[i], pts[i+1]


def exact_two_input_minimum(pbracket):
    """Exact minimum at alpha=3/2, x=y=L/2 via the finite candidate rule."""
    p0, p1 = pbracket
    blo, bhi = 1 - 2*p1, 1 - 2*p0        # bias b = t_alpha(L/2) = 1 - 2 p0
    biv = iv.mpf([rational(blo).a, rational(bhi).b])
    out = {}
    cand = {}
    cand['vertex_bsc_b_b'] = K(biv, biv)
    cand['vertices_with_a_coordinate_1'] = 1/L
    # edge t2 = b fixed, t1 free in (b, 1): E(b s) = E(s)
    g_edge = lambda s: E(biv*s) - E(s)
    br = scan_bracket(g_edge, bhi, Fraction(1) - Fraction(1, 10**9))
    if br:
        r = enclose_root(g_edge, *br)
        if r:
            siv = iv.mpf([rational(r[0]).a, rational(r[1]).b])
            cand['edge_root'] = K(siv, biv)
            out['edge_root_s'] = ends(siv, 15)
    # interior diagonal: E(s^2) = E(s)
    g_diag = lambda s: E(s*s) - E(s)
    br = scan_bracket(g_diag, bhi, Fraction(1) - Fraction(1, 10**9))
    sdiag = None
    if br:
        r = enclose_root(g_diag, *br)
        if r:
            sdiag = iv.mpf([rational(r[0]).a, rational(r[1]).b])
            cand['interior_diagonal'] = K(sdiag, sdiag)
            out['diagonal_root_s'] = ends(sdiag, 15)
    check(len(cand) == 4, 'all four distinct two-input candidate types found')
    # the edge with t2 = 1 is the degenerate constant face (value 1/L)
    out['candidate_values_times_L'] = {k: ends(v*L, 13)
                                       for k, v in cand.items()}
    best = cand.get('interior_diagonal')
    if best is not None:
        others = [v for k, v in cand.items() if k != 'interior_diagonal']
        check(all(best.a > v.b for v in others), 'diagonal candidate strictly largest')
        minimum = 1 - L*best/4                      # entropy / L
        out['exact_minimum_over_L'] = ends(minimum, 13)
        check(minimum.b < iv.mpf('0.748294215378').a, 'exact minimum below witness')
        check(iv.mpf('0.748259290046').b < minimum.a and minimum.b < iv.mpf('0.748259290047').a,
              'exact minimum inside the reported 12-digit enclosure')
        aopt = psi(sdiag)/L
        lam = (L/2)/(L - psi(sdiag))
        popt = (1 - sdiag)/2
        out['optimal_component_entropy_over_L'] = ends(aopt, 10)
        out['optimal_crossover_probability'] = ends(popt, 10)
        out['optimal_non_erased_probability'] = ends(lam, 10)
    out['bias_b'] = ends(biv, 15)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', default=None)
    args = ap.parse_args()
    sym = symbolic_checks()
    wit, pbr = witnesses()
    exact = exact_two_input_minimum(pbr)
    result = {
        'status': 'PASS' if not FAILURES else 'FAIL',
        'failures': FAILURES,
        'units': 'entropy divided by log(2) unless stated',
        'alpha': '3/2',
        'input_entropies': ['log(2)/2', 'log(2)/2'],
        'symbolic_checks': sym,
        'interval_decimal_precision': iv.dps,
        'witness_enclosures': wit,
        'BSC_crossover_dyadic_bracket': [str(pbr[0]), str(pbr[1])],
        'strict_comparison': 'lower witness < pure BEC < pure BSC < upper witness',
        'exact_two_input_minimum': exact,
        'environment': {'python': platform.python_version(), 'sympy': sp.__version__,
                        'mpmath': mpmath.__version__},
    }
    text = json.dumps(result, indent=2)
    print(text)
    if args.output:
        pathlib.Path(args.output).write_text(text + '\n')
    return 0 if not FAILURES else 1


if __name__ == '__main__':
    sys.exit(main())
