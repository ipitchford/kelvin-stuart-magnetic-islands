"""FLOAT ILLUSTRATION (no error control; not used in any proof) for Section 8 of the paper (eps = 0).

 (H1) The operator -d^2/dy^2 - 2 sech^2 y on the whole line has the eigenvalue -1 (eigenfunction sech y); on the
      half-line (0, L) with u(0) = 0 its lowest Dirichlet eigenvalue is positive and tends to 0 as L grows
      (Lemma 8.2: the form is nonnegative on functions with zero trace; tanh y is the zero-energy solution).
 (H2) The test function (3.40) of LLZ at eps = 0, psi = cos(x/2) sech^{1/2} y on T_{4 pi} x R, has
      <A_0 psi, psi> = -5 pi^2/4 (LLZ (3.41) with k = 1) but trace cos(x/2) on y = 0, so it is not in the
      closure of the range (Lemma 8.1).  Quadrature of the form.
Computed decimal values are printed after '= '; decimal parameters and thresholds never are (verify_compare.py
relies on this).
Run:  python -I -O harris_check.py
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
from scipy.linalg import eigh_tridiagonal

print('FLOAT ILLUSTRATION (not a certificate): eps = 0 (Harris sheet)')
for L in (10.0, 20.0, 40.0):
    n = 8000
    # whole line (-L, L), Dirichlet at both ends
    yy = np.linspace(-L, L, n + 2)[1:-1]; h = yy[1] - yy[0]
    d = 2 / h**2 - 2 / np.cosh(yy)**2; o = -np.ones(n - 1) / h**2
    lam_full = eigh_tridiagonal(d, o, select='i', select_range=(0, 0), eigvals_only=True)[0]
    # half line (0, L), u(0) = 0 and u(L) = 0
    yh = np.linspace(0, L, n + 2)[1:-1]; hh = yh[1] - yh[0]
    dh = 2 / hh**2 - 2 / np.cosh(yh)**2; oh = -np.ones(n - 1) / hh**2
    lam_half = eigh_tridiagonal(dh, oh, select='i', select_range=(0, 0), eigvals_only=True)[0]
    print('(H1) L %4.0f: lowest eigenvalue on (-L, L) = %.5f (whole-line value -1) ; on (0, L) with u(0) = 0: lowest eigenvalue = %.5f, positive: %s'
          % (L, lam_full, lam_half, lam_half > 0))
# (H2) <A_0 psi, psi> over [0, 4 pi] x R for psi = cos(x/2) sech^{1/2} y, by separated 1D quadratures
y = np.linspace(-40, 40, 400001); dy = y[1] - y[0]
sech = 1 / np.cosh(y)
Ix_cos2 = 2 * np.pi; Ix_sin2 = 2 * np.pi            # int_0^{4 pi} cos^2(x/2) = int sin^2(x/2) = 2 pi
f = np.sqrt(sech); fy = -0.5 * np.sqrt(sech) * np.tanh(y)
grad2 = 0.25 * Ix_sin2 * np.sum(f**2) * dy + Ix_cos2 * np.sum(fy**2) * dy
pot = Ix_cos2 * np.sum(2 * sech**2 * f**2) * dy
Q = grad2 - pot
xs = np.linspace(0, 4 * np.pi, 4001)
trace = np.cos(xs / 2) * np.sqrt(1 / np.cosh(0.0))         # psi(x, 0)
print('(H2) <A_0 psi, psi> = %.6f ; -5 pi^2/4 = %.6f ; trace on y = 0 is cos(x/2): max |psi(x, 0)| = %.6f'
      % (Q, -5 * np.pi**2 / 4, np.max(np.abs(trace))))
