"""Exact symbolic checks (SymPy) of the identities used in the proofs of the paper.

Each identity is checked by simplifying the difference of its two sides to 0; a result of 0 proves the
identity (up to the correctness of SymPy).  A difference that does not simplify to 0 is reported as FAIL.
The negative controls N1-N6 are mutated identities that must NOT simplify to 0, so that the checker is
seen to be able to fail.  No assert statements: every decision is printed and the exit status is 1 if any
check fails.  Run:  python -I -O symcheck.py

Notation as in the paper: C = cosh y + eps cos x, phi = ln(C/sqrt(1-eps^2)), g' = 2(1-eps^2)/C^2,
B = (B1, B2) = (sinh y, eps sin x)/C, D f = B1 f_x + B2 f_y, tau = sin x/C, u = C - (1+eps).
"""
import sys
import sympy as sp

x, y = sp.symbols('x y', real=True)
yp = sp.symbols('y_p', positive=True)          # y > 0 (upper open region)
yn = sp.symbols('y_n', negative=True)          # y < 0 (lower open region)
e = sp.symbols('epsilon', positive=True)
c = sp.symbols('c', positive=True)
cc = sp.symbols('cc')
ux, uy = sp.symbols('u_x u_y')                 # placeholders for the partial derivatives of u
s_, t_ = sp.symbols('s t', positive=True)
C = sp.cosh(y) + e * sp.cos(x)
phi = sp.log(C / sp.sqrt(1 - e**2))
gp = 2 * (1 - e**2) / C**2
B1 = sp.sinh(y) / C
B2 = e * sp.sin(x) / C
tau = sp.sin(x) / C
u = C - (1 + e)


def lap(f):
    return sp.diff(f, x, 2) + sp.diff(f, y, 2)


def D(f):
    return B1 * sp.diff(f, x) + B2 * sp.diff(f, y)


def zero(expr):
    ex = sp.simplify(expr)
    if ex == 0:
        return True
    ex = sp.simplify(sp.expand(sp.expand_trig(ex.rewrite(sp.exp))))
    return ex == 0


results = []


def check(label, *conds, expect=True):
    """Each cond is the outcome of zero(...); the check passes if every outcome equals `expect`."""
    ok = all(bool(cd) == expect for cd in conds)
    results.append(ok)
    print('%-106s %s' % (label, 'PASS' if ok else 'FAIL'), flush=True)


check("1. (F1) -Lap phi = g(phi), g(s) = -e^{-2s}; g'(phi) = 2 e^{-2 phi} = 2(1-eps^2)/C^2",
      zero(-lap(phi) + sp.exp(-2 * phi)), zero(gp - 2 * sp.exp(-2 * phi)))
check("2. (F2) B = grad^perp phi = (phi_y, -phi_x); div B = 0; D phi = 0",
      zero(B1 - sp.diff(phi, y)), zero(B2 + sp.diff(phi, x)), zero(sp.diff(B1, x) + sp.diff(B2, y)), zero(D(phi)))
check("3. (2.2) D y = eps tau and tau = -phi_x/eps",
      zero(D(y) - e * tau), zero(tau + sp.diff(phi, x) / e))
check("4. (F3) A~ tau = -Lap tau - g' tau = 0",
      zero(-lap(tau) - gp * tau))
check("5. (F4) u = 2 sinh^2(y/2) - 2 eps sin^2(x/2); D u = 0; u = 0 at (0,0), u = -2 eps at (pi,0)",
      zero(u - (2 * sp.sinh(y / 2)**2 - 2 * e * sp.sin(x / 2)**2)), zero(D(u)),
      zero(u.subs({x: 0, y: 0})), zero(u.subs({x: sp.pi, y: 0}) + 2 * e))
xs = sp.symbols('x_s', positive=True)
uh = 2 * sp.sinh(y / 2)**2 - 2 * e * sp.sin(x / 2)**2          # u in half-angle form (equal to u by check 5)
Ys = 2 * sp.asinh(sp.sqrt(e) * sp.sin(xs / 2))
check("6. (F4) separatrix: u(x, 2 arsinh(sqrt(eps) sin(x/2))) = 0",
      zero(uh.subs({x: xs, y: Ys})))
Y = 2 * sp.asinh(sp.sqrt(c / 2 + e * sp.sin(x / 2)**2))
check("7. (F5) u(x, Y(x,c)) = c for Y = 2 arsinh sqrt(c/2 + eps sin^2(x/2)); on level sets -u_x/u_y = B2/B1",
      zero(uh.subs(y, Y) - c), zero(-sp.diff(u, x) / sp.diff(u, y) - B2 / B1))
# D is a first-order operator, so D[F(x,u)] = (d_x F)(x,u) D x + (d_c F)(x,u) D u for every C^1 function F (chain
# rule); the content is D x = B1 and D u = 0.  One sample F is evaluated as a consistency check only.
Ftest = sp.sin(x) * cc**2 + sp.exp(cc) * sp.cos(2 * x)        # a sample F(x, c), consistency only
chain = D(Ftest.subs(cc, u)) - B1 * sp.diff(Ftest, x).subs(cc, u)
check("8. (F5) D x = B1 and D u = 0, so D[F(x,u)] = B1 (d_x F)(x,u) by the chain rule: D = B1 d_x at fixed c; one sample F",
      zero(D(x) - B1), zero(D(u)), zero(chain))
G = 2 * sp.asinh(sp.sqrt(c / 2))
check("9. (2.3) G(c) = 2 arsinh sqrt(c/2): cosh G = 1 + c (so G = arccosh(1+c)); G'(c) = 1/sqrt(c(c+2)); eta(0,y) = sgn(y) G(2 sinh^2(y/2)) = y for y > 0 and for y < 0 (sinh(eta/2) = sinh(y/2))",
      zero(1 + 2 * sp.sinh(G / 2)**2 - (1 + c)), zero(sp.cosh(2 * t_) - 1 - 2 * sp.sinh(t_)**2),
      zero(sp.diff(G, c) - 1 / sp.sqrt(c * (c + 2))),
      zero(sp.sinh(G.subs(c, 2 * sp.sinh(yp / 2)**2) / 2) - sp.sinh(yp / 2)),      # sinh is injective
      zero(sp.sinh(-G.subs(c, 2 * sp.sinh(yn / 2)**2) / 2) - sp.sinh(yn / 2)))
U = sp.Function('U')                                          # u on O, an undefined function with values c > 0


def grad_eta_diff(s_eta, s_formula):
    """[d_x(s_eta G(U)) - s_formula U_x/sqrt(U(U+2)), the same for d_y], with U(x,y) -> c > 0 after differentiation."""
    eta = s_eta * G.subs(c, U(x, y))
    out = []
    for var, us in ((x, ux), (y, uy)):
        dd = sp.diff(eta, var).subs(sp.Derivative(U(x, y), var), us).subs(U(x, y), c)
        out.append(dd - s_formula * us / sp.sqrt(c * (c + 2)))
    return out


check("10. (2.4) grad eta = sgn(y) grad u/sqrt(u(u+2)) on O: eta = G(u) on O_+, -G(u) on O_- (both components); sqrt(2c) sqrt(1+c/2) = sqrt(c(c+2))",
      *[zero(d) for d in grad_eta_diff(1, 1) + grad_eta_diff(-1, -1)],
      zero(sp.sqrt(2 * c) * sp.sqrt(1 + c / 2) - sp.sqrt(c * (c + 2))))
gu = [sp.diff(u, x), sp.diff(u, y)]
check("11. |grad u|^2 = eps^2 sin^2 x + sinh^2 y; u(u+2) = sinh^2 y - 4 eps sin^2(x/2) cosh y + 4 eps^2 sin^4(x/2)",
      zero(gu[0]**2 + gu[1]**2 - (e**2 * sp.sin(x)**2 + sp.sinh(y)**2)),
      zero(u * (u + 2) - (sp.sinh(y)**2 - 4 * e * sp.sin(x / 2)**2 * sp.cosh(y) + 4 * e**2 * sp.sin(x / 2)**4)))
check("12. Lemma 4.1: d_x tau(0,y) = 1/(cosh y + eps); e^{i pi a} - e^{-i pi a} = 2 i sin(pi a)",
      zero(sp.diff(tau, x).subs(x, 0) - 1 / (sp.cosh(y) + e)),
      zero(sp.exp(sp.I * sp.pi * s_) - sp.exp(-sp.I * sp.pi * s_) - 2 * sp.I * sp.sin(sp.pi * s_)))
chi, zeta = sp.Function('chi'), sp.Function('zeta')
Acut = 1 - chi(y) * zeta(x / y)
DA_formula = -chi(y) * sp.Subs(sp.Derivative(zeta(cc), cc), cc, x / y).doit() * (B1 / y - B2 * x / y**2) \
    - zeta(x / y) * sp.Derivative(chi(y), y) * B2
check("13. Section 5: D A = -chi(y) zeta'(x/y) (B1/y - B2 x/y^2) - zeta(x/y) chi'(y) B2 for A = 1 - chi(y) zeta(x/y)",
      zero(D(Acut) - DA_formula))
b = sp.cos(sp.pi * x)**2 * sp.sin(sp.pi * (y - 1) / 2)**2
Eb = sp.integrate(sp.integrate(sp.diff(b, x)**2 + sp.diff(b, y)**2, (x, -sp.Rational(1, 2), sp.Rational(1, 2))), (y, 1, 3))
Is2 = sp.integrate(sp.sin(sp.pi * (y - 1) / 2)**2, (y, 1, 3))
check("14. (6.2) b in C^1: b, b_x vanish at x = +-1/2 and b, b_y at y = 1, 3; int |grad b|^2 = 15 pi^2/32; int_1^3 sin^2(pi(y-1)/2) dy = 1",
      *[zero(ex.subs(x, v)) for ex in (b, sp.diff(b, x)) for v in (-sp.Rational(1, 2), sp.Rational(1, 2))],
      *[zero(ex.subs(y, v)) for ex in (b, sp.diff(b, y)) for v in (1, 3)],
      zero(Eb - 15 * sp.pi**2 / 32), zero(Is2 - 1))
print('    int |grad b|^2 =', sp.nsimplify(Eb / sp.pi**2), '* pi^2')
S, K, E = sp.symbols('S K E', positive=True)
q = -4 * t_ * S * K + t_**2 * E
tstar = sp.solve(sp.diff(q, t_), t_)[0]
check("15. Theorem A: min_t (-4 t s k + t^2 E) at t = 2 s k/E, value -4 s^2 k^2/E; with E = 15 pi^2/32: t = 64 s k/(15 pi^2), value -128 s^2 k^2/(15 pi^2)",
      zero(tstar - 2 * S * K / E), zero(q.subs(t_, tstar) + 4 * S**2 * K**2 / E),
      zero((2 * S * K / E).subs(E, 15 * sp.pi**2 / 32) - 64 * S * K / (15 * sp.pi**2)),
      zero((-4 * S**2 * K**2 / E).subs(E, 15 * sp.pi**2 / 32) + 128 * S**2 * K**2 / (15 * sp.pi**2)))
h = sp.tanh(y)
w = sp.Function('w')(y)
cw = h * w
lhs = sp.diff(cw, y)**2 - 2 * sp.sech(y)**2 * cw**2
rhs = h**2 * sp.diff(w, y)**2 + sp.diff(sp.diff(h, y) / h * cw**2, y)
check("16. Lemma 8.2: h = tanh y: h'' = -2 sech^2 y h; (hw)'^2 - 2 sech^2 (hw)^2 = h^2 w'^2 + ((h'/h)(hw)^2)'; h'/h = 2/sinh 2y",
      zero(sp.diff(h, y, 2) + 2 * sp.sech(y)**2 * h), zero(lhs - rhs), zero(sp.diff(h, y) / h - 2 / sp.sinh(2 * y)))
C0 = C.subs(e, 0)
gam0 = sp.sqrt(1 - 0) * sp.sinh(y) / C0
psi_llz0 = sp.cos(x / 2) * (1 - gam0**2)**sp.Rational(1, 4)
pot0 = 2 * sp.sin(x / 2) * sp.sech(y)**sp.Rational(1, 2) / sp.tanh(y)
check("17. Section 8, eps = 0: B = (tanh y, 0), g'_0 = 2 sech^2 y, gamma_0 = tanh y, (3.40) = cos(x/2) sech^{1/2} y = D_0[2 sin(x/2) sech^{1/2} y / tanh y]",
      zero(B1.subs(e, 0) - sp.tanh(y)), zero(B2.subs(e, 0)), zero(gp.subs(e, 0) - 2 * sp.sech(y)**2),
      zero(gam0 - sp.tanh(y)),
      *[zero((psi_llz0 - sp.cos(x / 2) * sp.sech(y)**sp.Rational(1, 2)).subs(y, yv)) for yv in (yp, yn)],
      *[zero((sp.tanh(y) * sp.diff(pot0, x) - sp.cos(x / 2) * sp.sech(y)**sp.Rational(1, 2)).subs(y, yv)) for yv in (yp, yn)])
# Negative controls: each mutated identity must NOT simplify to 0.
check("N1. control: 4 with g'/2 in place of g' must not simplify to 0", zero(-lap(tau) - gp * tau / 2), expect=False)
check("N2. control: 6 with eps in place of sqrt(eps) must not simplify to 0",
      zero(uh.subs({x: xs, y: 2 * sp.asinh(e * sp.sin(xs / 2))})), expect=False)
check("N3. control: 16 with +2 sech^2 in place of -2 sech^2 must not simplify to 0",
      zero(sp.diff(cw, y)**2 + 2 * sp.sech(y)**2 * cw**2 - rhs), expect=False)
check("N4. control: 14 with 15 pi^2/16 must not hold", zero(Eb - 15 * sp.pi**2 / 16), expect=False)
check("N5. control: 10 with +G(u) in place of -G(u) on O_- must not simplify to 0",
      *[zero(d) for d in grad_eta_diff(1, -1)], expect=False)
check("N6. control: 9 with +G in place of -G for y < 0 must not simplify to 0",
      zero(sp.sinh(G.subs(c, 2 * sp.sinh(yn / 2)**2) / 2) - sp.sinh(yn / 2)), expect=False)

ok_all = all(results)
print('%d of %d checks pass' % (sum(results), len(results)))
print('OVERALL symcheck: %s' % ('PASS' if ok_all else 'FAIL'))
sys.exit(0 if ok_all else 1)
