"""FLOAT ILLUSTRATION (no error control; not used in any proof).  Not a certificate.

Usage:  python -I -O float_check.py EPS ALPHA      (0 < EPS < 1, ALPHA not an integer)
Notation as in the paper; tau = sin x/C, F1 = F_alpha = e^{i pi alpha sgn x} tau on the cell |x| < pi.
 (1) Q[F1] = int_cell |grad F1|^2 - g'|F1|^2 = 0 (midpoint rule on the cell (0, 2 pi) x (-30, 30));
 (2) the integrals of tau over closed field lines C = const inside the islands vanish (ds = dx/|B1|);
 (3) the bilinear form Q(F1, H) for the bump H = i b of (6.2) equals -2 sin(pi alpha) k_eps (formula (4.2));
 (4) Q[F1 + t H] at t* = 2 sin(pi alpha) k_eps / E_b is negative and below the bound -4 sin^2(pi alpha) k_eps^2/E_b
     up to the term t*^2 int g' b^2;
 (5) the approximants Psi_delta of Proposition 5.1 (A = 1 - chi(y) zeta(x/y), delta = delta_0/n, delta_0 = (1-eps)/16)
     satisfy D Psi_delta = F1 + e_delta (central differences along B, step 1e-6, at random points of the cell,
     of the disc of radius 2 r_delta and of the theta layer; seed 20261224); e_delta vanishes at every sampled
     point with |p| > r_delta (random points of the cell |x| < pi, |y| < 4, of the disc and of the layer
     0 < u < 2 delta along the whole separatrix, and a grid of [-pi, pi] x [-2, 2] with step about 0.01), and
     is nonzero at some sampled point (so the test is not vacuous); Psi_delta vanishes on the seam x = 0 and its
     Bloch extension matches at x = +-pi.  The values ||grad e_delta||^2/delta (grid quadrature on the square
     |x|, |y| <= r_delta + 0.02, which contains the support) are printed as observed values, without a test;
 (6) the potential Psi_H of the bump (Bloch line integral of Lemma 6.1) satisfies D Psi_H = H (finite differences).
Printed comparisons are thresholds (True/False) so that the output is stable across machines.  Computed decimal
values are printed after '= '; decimal parameters and thresholds never are (verify_compare.py relies on this).
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import sys
import numpy as np

eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
alpha = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0/3.0
PI = np.pi
s = np.sqrt(1 - eps**2)
ph = np.exp(1j*alpha*PI)

def C(x, y): return np.cosh(y) + eps*np.cos(x)
def gp(x, y): return 2*(1 - eps**2)/C(x, y)**2
def tau(x, y): return np.sin(x)/C(x, y)
def tau_x(x, y): return np.cos(x)/C(x, y) + eps*np.sin(x)**2/C(x, y)**2
def tau_y(x, y): return -np.sin(x)*np.sinh(y)/C(x, y)**2
def B1(x, y): return np.sinh(y)/C(x, y)          # B = grad^perp phi = (phi_y, -phi_x)
def B2(x, y): return eps*np.sin(x)/C(x, y)
def u_fn(x, y): return np.cosh(y) - 1 - eps*(1 - np.cos(x))   # u = C - (1+eps); u<0 eye, u=0 separatrix

out = []
def say(*a):
    line = ' '.join(str(v) for v in a); print(line); out.append(line)

say('FLOAT ILLUSTRATION (not a certificate): parameters eps %.4f, alpha %.6f' % (eps, alpha))
# (1) Q[F1] over the cell, midpoint rule
nx, ny, Y = 1600, 4000, 30.0
hx, hy = 2*PI/nx, 2*Y/ny
x = (np.arange(nx) + 0.5)*hx; y = -Y + (np.arange(ny) + 0.5)*hy
X, YY = np.meshgrid(x, y, indexing='ij')
E1 = np.sum(tau_x(X, YY)**2 + tau_y(X, YY)**2)*hx*hy
M1 = np.sum(gp(X, YY)*tau(X, YY)**2)*hx*hy
say('(1) E[F1] = %.8f, M[F1] = %.8f, exact M[tau] = 8 pi/(3(1-eps^2)) = %.8f; |Q[F1]| = |E - M| < 1e-8: %s'
    % (E1, M1, 8*PI/(3*(1-eps**2)), abs(E1 - M1) < 1e-8))

# (2) eye averages: oint tau ds over Gamma(c): cosh y = c - eps cos x, ds = dx/|B1| on both branches
def eye_avg(c):
    # x range where c - eps cos x >= 1 ; substitute x = pi + (xmax-pi) sin(theta) to soften endpoints
    xm = np.arccos((c - 1)/eps)          # in (0, pi)
    th = (np.arange(200000) + 0.5)/200000*PI - PI/2
    xx = PI + (PI - xm)*np.sin(th); jac = (PI - xm)*np.cos(th)
    yy = np.arccosh(np.maximum(c - eps*np.cos(xx), 1.0))
    with np.errstate(divide='ignore', invalid='ignore'):
        f = np.where(yy > 0, tau(xx, yy)/np.abs(B1(xx, yy)), 0.0)
    tot = 2*np.sum(f*jac)*(PI/200000)
    per = 2*np.sum(np.where(yy > 0, 1/np.abs(B1(xx, yy)), 0.0)*jac)*(PI/200000)
    return tot, per
for frac in [0.1, 0.5, 0.9, 0.99]:
    c = (1 - eps) + frac*2*eps
    tot, per = eye_avg(c)
    say('(2) closed field line at level C %.5f (period = %.4f): |oint tau ds| < 1e-6: %s' % (c, per, abs(tot) < 1e-6))

# bump: B_b(x,y) = cos^2(pi x) on |x|<=1/2  times  sin^2(pi (y-1)/2) on 1<=y<=3
def beta(x): return np.where(np.abs(x) <= 0.5, np.cos(PI*x)**2, 0.0)
def beta_p(x): return np.where(np.abs(x) <= 0.5, -PI*np.sin(2*PI*x), 0.0)
def gam(y): return np.where((y >= 1) & (y <= 3), np.sin(PI*(y - 1)/2)**2, 0.0)
def gam_p(y): return np.where((y >= 1) & (y <= 3), (PI/2)*np.sin(PI*(y - 1)), 0.0)
n2 = 2000
xs = -0.5 + (np.arange(n2) + 0.5)/n2; ys = 1 + 2*(np.arange(2*n2) + 0.5)/(2*n2)
XB, YB = np.meshgrid(xs, ys, indexing='ij'); dA = (1.0/n2)*(2.0/(2*n2))
Bb = beta(XB)*gam(YB); Bbx = beta_p(XB)*gam(YB); Bby = beta(XB)*gam_p(YB)
say('    min u on supp b = %.4f (> 0: outside the islands)' % np.min(u_fn(XB, YB)))
Eb = np.sum(Bbx**2 + Bby**2)*dA; Mb = np.sum(gp(XB, YB)*Bb**2)*dA
yb = 1 + 2*(np.arange(400000) + 0.5)/400000
Kb = np.sum(gam(yb)/(np.cosh(yb) + eps))*2/400000
say('    E_b = %.8f (exact 15 pi^2/32 = %.8f), int g\' b^2 = %.8f, k_eps = %.8f' % (Eb, 15*PI**2/32, Mb, Kb))
# (3) linear term over the support of H (in the window x in (-1/2,1/2): F1 = e^{i alpha pi sgn x} tau)
phase = np.where(XB > 0, ph, np.conj(ph))
F1, F1x, F1y = phase*tau(XB, YB), phase*tau_x(XB, YB), phase*tau_y(XB, YB)
H, Hx, Hy = 1j*Bb, 1j*Bbx, 1j*Bby
Qbil = np.sum(F1x*np.conj(Hx) + F1y*np.conj(Hy) - gp(XB, YB)*F1*np.conj(H))*dA
fq = -2*np.sin(PI*alpha)*Kb
say('(3) Q(F1,H) by area quadrature: real part = %.7f, |imaginary part| < 1e-12: %s ; formula (4.2): -2 sin(pi alpha) k_eps = %.7f ; |difference| < 1e-6: %s'
    % (Qbil.real, abs(Qbil.imag) < 1e-12, fq, abs(Qbil - fq) < 1e-6))
# (4) the minimum over t
ts = 2*np.sin(PI*alpha)*Kb/Eb
Qmin = -4*ts*np.sin(PI*alpha)*Kb + ts**2*(Eb - Mb)
say('(4) t* = %.6f: Q[F1 + t* H] = %.6f (bound -4 sin^2(pi alpha) k_eps^2/E_b = %.6f); negative: %s'
    % (ts, Qmin, -4*np.sin(PI*alpha)**2*Kb**2/Eb, Qmin < 0))

# (5) admissibility: the approximants of Proposition 5.1, A = 1 - chi(y) zeta(x/y), 0 < delta <= delta_0 = (1-eps)/16.
# D Psi_delta is evaluated as a directional derivative along B (central difference with step s along B(p)),
# which does not depend on a grid; the identity checked is D Psi_delta = F1 + e_delta.
def smoothstep(t):  # 0 for t<=0, 1 for t>=1, C^2
    t = np.clip(t, 0, 1); return t*t*t*(10 - 15*t + 6*t*t)
def dsmooth(t):
    tt = np.clip(t, 0, 1); return np.where((t > 0) & (t < 1), 30*tt*tt*(1 - tt)**2, 0.0)
def theta(t): return smoothstep(2*t - 1)            # 0 on t<=1/2, 1 on t>=1
def zeta(t): return 1 - smoothstep(2*np.abs(t) - 1)  # 1 on |t|<=1/2, 0 on |t|>=1
def zeta_p(t): return -dsmooth(2*np.abs(t) - 1)*2*np.sign(t)
chi, chi_p = zeta, zeta_p                            # same profile

def _parts(x, y, d):
    u = u_fn(x, y)
    phs = np.where(x >= 0, ph, np.conj(ph))
    with np.errstate(divide='ignore', invalid='ignore'):
        eta = np.sign(y)*np.arccosh(1 + np.maximum(u, 0))
        yy = np.where(y != 0, y, 1.0); t = x/yy
        Z = np.where(y != 0, zeta(t), 0.0)
        Zp = np.where(y != 0, zeta_p(t), 0.0)
    A = 1 - chi(y)*Z
    return u, phs, eta, A, theta(u/d), t, yy, Z, Zp

def Psi_delta(x, y, d):
    u, phs, eta, A, th, t, yy, Z, Zp = _parts(x, y, d)
    return np.where(u > 0, phs*(y - eta*(1 - A*(1 - th)))/eps, phs*y/eps)

def e_delta(x, y, d):
    u, phs, eta, A, th, t, yy, Z, Zp = _parts(x, y, d)
    b1, b2 = B1(x, y), B2(x, y)
    DA = -chi(y)*Zp*(b1/yy - b2*x/yy**2) - Z*chi_p(y)*b2     # D_eps A for A = 1 - chi(y) zeta(x/y)
    return np.where(u > 0, phs*eta*(1 - th)*DA/eps, 0.0)

def F1_cell(x, y): return np.where(x >= 0, ph, np.conj(ph))*tau(x, y)

rng = np.random.default_rng(20261224)
d0 = (1 - eps)/16
s_dir = 1e-6
for d in [d0, d0/3, d0/10, d0/30]:
    r_d = 2*np.sqrt(d/(1 - eps))
    N = 20000
    xc = rng.uniform(-PI, PI, N); yc = rng.uniform(-4, 4, N)                       # whole cell
    rr = 2*r_d*np.sqrt(rng.uniform(0, 1, N)); aa = rng.uniform(0, 2*PI, N)
    xd = rr*np.cos(aa); yd = rr*np.sin(aa)                                        # disc around the X-point
    xl = rng.uniform(-PI, PI, N); cl = rng.uniform(d/2, d, N)                     # theta layer d/2 < u < d
    yl = np.where(rng.uniform(0, 1, N) < 0.5, 1, -1)*2*np.arcsinh(np.sqrt(cl/2 + eps*np.sin(xl/2)**2))
    out = []
    for (x, y) in [(xc, yc), (xd, yd), (xl, yl)]:
        keep = (np.abs(x) > 1e-4) & (np.hypot(x, y) > 1e-4)
        x, y = x[keep], y[keep]
        b1, b2 = B1(x, y), B2(x, y)
        DPs = (Psi_delta(x + s_dir*b1, y + s_dir*b2, d) - Psi_delta(x - s_dir*b1, y - s_dir*b2, d))/(2*s_dir)
        res = DPs - F1_cell(x, y) - e_delta(x, y, d)
        out.append(np.max(np.abs(res)))
    # energy of e_delta on a grid covering its support (support radius <= r_delta)
    a = r_d + 0.02; n = 1201
    g = np.linspace(-a, a, n); h = g[1] - g[0]
    Xw, Yw = np.meshgrid(g, g, indexing='ij')
    ed = e_delta(Xw, Yw, d)
    ex, ey = np.gradient(ed, h, h, edge_order=2)
    He = np.sum(np.abs(ex)**2 + np.abs(ey)**2)*h*h
    # support: e_delta must vanish at every sampled point outside the disc of radius r_delta
    xs_ = rng.uniform(-PI, PI, N); cs_ = rng.uniform(0, 2*d, N)                   # layer 0 < u < 2 delta
    ys_ = np.where(rng.uniform(0, 1, N) < 0.5, 1, -1)*2*np.arcsinh(np.sqrt(cs_/2 + eps*np.sin(xs_/2)**2))
    gx2 = np.linspace(-PI, PI, 629); gy2 = np.linspace(-2, 2, 401)
    Xg, Yg = np.meshgrid(gx2, gy2, indexing='ij')
    supp_out, supp_any = True, bool(np.any(np.abs(ed) > 0))
    for (x, y) in [(xc, yc), (xd, yd), (xs_, ys_), (Xg.ravel(), Yg.ravel())]:
        ev = e_delta(x, y, d)
        far = np.hypot(x, y) > r_d
        supp_out = supp_out and not bool(np.any(np.abs(ev[far]) > 0))
        supp_any = supp_any or bool(np.any(np.abs(ev) > 0))
    # seam and Bloch matching of Psi_delta
    ys = np.linspace(-4, 4, 4001); ys = ys[ys != 0]
    seam = np.max(np.abs(Psi_delta(np.zeros_like(ys), ys, d)))
    bloch = np.max(np.abs(Psi_delta(np.full_like(ys, PI - 1e-12), ys, d) - np.exp(2j*PI*alpha)*Psi_delta(np.full_like(ys, -PI + 1e-12), ys, d)))
    say('(5) delta = delta_0/%d: max |D Psi_delta - F1 - e_delta| < 1e-4 on the cell, the disc and the theta layer: %s ; '
        'observed ||grad e_delta||^2/delta = %.4g ; e_delta = 0 at every sampled point with |p| > r_delta: %s ; '
        'e_delta nonzero at some sampled point: %s ; |Psi_delta| < 1e-10 on the seam: %s ; Bloch mismatch at x = pi < 1e-10: %s'
        % (round(d0/d), max(out) < 1e-4, He/d, supp_out, supp_any, seam < 1e-10, bloch < 1e-10))

# (6) potential of the bump: Psi_H(x,c) = (e^{2 pi i alpha}-1)^{-1} int_x^{x+2pi} H/b1 dx' along y = Y_c(x')
def H_bloch(xp, yp):
    k = np.floor((xp + PI)/(2*PI)); xr = xp - 2*PI*k
    return np.exp(2j*PI*alpha*k)*1j*beta(xr)*gam(yp)
def Psi_H(x, y):
    c = C(x, y)
    xp = x + 2*PI*(np.arange(40000) + 0.5)/40000
    yp = np.arccosh(c - eps*np.cos(xp))
    b1 = np.sinh(yp)/c
    return np.sum(H_bloch(xp, yp)/b1)*(2*PI/40000)/(np.exp(2j*PI*alpha) - 1)
hh = 1e-4
for (x0, y0) in [(0.1, 1.5), (-0.3, 2.2), (0.0, 1.2), (2.0, 1.8), (0.2, 0.9)]:
    if u_fn(x0, y0) <= 0: continue
    gx_ = (Psi_H(x0 + hh, y0) - Psi_H(x0 - hh, y0))/(2*hh)
    gy_ = (Psi_H(x0, y0 + hh) - Psi_H(x0, y0 - hh))/(2*hh)
    DPH = B1(x0, y0)*gx_ + B2(x0, y0)*gy_
    Hv = complex(H_bloch(np.array(x0), np.array(y0)))
    say('(6) at (%.2f, %.2f): H = %.6fi ; |D Psi_H - H| < 1e-5: %s' % (x0, y0, Hv.imag, abs(DPH - Hv) < 1e-5))
