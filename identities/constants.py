"""Ball-arithmetic (Arb, through python-flint) checks of the numerical constants used in the proofs.

Every decision is a comparison of balls that is certain (arb < and > are True only when they hold for every
point of the balls); a comparison that cannot be decided counts as FAIL.  No assert statements; the exit
status is 1 if any decision fails.  Run:  python -I -O constants.py

  K1  u_K = 2 sinh^2(1/2) - 2 sin^2(1/4) > 0.42                         (6.1): the bump lies outside the islands
  K2  2 sinh^2(1/4) > 1/16                                              Lemma 5.3(b): u(0,y) > delta_0 >= delta for |y| >= 1/2
  K3  2 sinh^2(1) - 2 > 1/16                                            Lemma 5.3(d): theta_delta = 1 for |y| >= 2
  K4  cosh 1 - 1 < 1, sinh 1 < 1.2, 1.2 sqrt 2 < 1.7                   Lemma 5.3(c) and Proposition 5.1 (gradient bounds)
  K5  e^2 > 4: for |y| >= 2, C >= cosh y - 1 >= e^{|y|}/2 - 1 >= e^{|y|}/4, so g' <= 32 e^{-2|y|}         (2.1)
  K6  sinh 1 / (cosh 3 + 1) > 0.1                                       Lemma 6.1: B_{eps,1} bounded below on supp b
  K7  k_1 = int_1^3 sin^2(pi (y-1)/2) / (cosh y + 1) dy > 0.2           proof of Theorem A (acb.integral)
  K8  (128 / (15 pi^2)) k_1^2 > 0.034                                   (6.3)
  K9  |int |grad b|^2 - 15 pi^2/32| < 1e-25 from 1D integrals: rigorous numerical agreement with the exact value,
      which symcheck.py item 14 proves; a cross-check, not a proof of the equality
  K10 elementary bound of Section 6: |int_1^3 sin^2(pi (y-1)/2) dy - 1| < 1e-20 (cross-check; the exact value 1
      is proved by symcheck.py item 14), 1/(cosh 3 + 1) > 0.09 (so k_1 > 0.09), (128 / (15 pi^2)) 0.09^2 > 0.0070
  K11 the imaginary parts of the six quadratures (K7, K9, K10) contain 0 and are below 1e-20, so the real parts
      used above are the real integrals
  N1, N2  negative controls: k_1 > 0.215 and u_K > 0.421 must NOT be certified (true values 0.21477..., 0.42066...).
  N3  negative control: a quadrature with imaginary part 1e-30 x must NOT pass the test of K11.
"""
import sys
from flint import arb, acb, ctx

ctx.prec = 128
PI = arb.pi()
TOL = arb(10) ** -30
results = []


def decide(label, ok):
    results.append(bool(ok))
    print('%-86s %s' % (label, 'PASS' if ok else 'FAIL'), flush=True)


imag_parts = []


def imag_ok(im):
    return im.contains(0) and abs(im) < arb(10) ** -20


def integral(f, a, b):
    r = acb.integral(lambda z, analytic: f(z), a, b, rel_tol=TOL)
    imag_parts.append(r.imag)
    return r.real, r.imag


half, quarter = arb(1) / 2, arb(1) / 4
uK = 2 * half.sinh() ** 2 - 2 * quarter.sin() ** 2
print('K1 u_K =', uK.str(20, radius=True))
decide('K1 u_K > 0.42', uK > arb('0.42'))
v2 = 2 * quarter.sinh() ** 2
print('K2 2 sinh^2(1/4) =', v2.str(20, radius=True))
decide('K2 2 sinh^2(1/4) > 1/16', v2 > arb(1) / 16)
v3 = 2 * arb(1).sinh() ** 2 - 2
print('K3 2 sinh^2(1) - 2 =', v3.str(20, radius=True))
decide('K3 2 sinh^2(1) - 2 > 1/16', v3 > arb(1) / 16)
decide('K4 cosh 1 - 1 < 1', arb(1).cosh() - 1 < 1)
decide('K4 sinh 1 < 1.2', arb(1).sinh() < arb('1.2'))
decide('K4 1.2 sqrt 2 < 1.7', arb('1.2') * arb(2).sqrt() < arb('1.7'))
# K5: for |y| >= 2, cosh|y| - 1 >= e^{|y|}/2 - 1 >= e^{|y|}/4 since e^{|y|} >= e^2 > 4; then C >= cosh y - 1 >= e^{|y|}/4
decide('K5 e^2 > 4 (so cosh y - 1 >= e^{|y|}/4 and g\' <= 2/(e^{2|y|}/16) = 32 e^{-2|y|} for |y| >= 2)', arb(2).exp() > 4)
v6 = arb(1).sinh() / (arb(3).cosh() + 1)
print('K6 sinh 1/(cosh 3 + 1) =', v6.str(20, radius=True))
decide('K6 sinh 1/(cosh 3 + 1) > 0.1', v6 > arb('0.1'))
k1, k1i = integral(lambda z: (PI * (z - 1) / 2).sin() ** 2 / (z.cosh() + 1), 1, 3)
print('K7 k_1 =', k1.str(20, radius=True), ' (imaginary part', k1i.str(5, radius=True) + ')')
decide('K7 k_1 > 0.2', k1 > arb('0.2'))
v8 = arb(128) / (15 * PI ** 2) * k1 ** 2
print('K8 (128/(15 pi^2)) k_1^2 =', v8.str(20, radius=True))
decide('K8 (128/(15 pi^2)) k_1^2 > 0.034', v8 > arb('0.034'))
ib2, _ = integral(lambda z: (PI * z).cos() ** 4, -half, half)                       # int beta^2
ibp2, _ = integral(lambda z: (PI * (2 * PI * z).sin()) ** 2, -half, half)           # int beta'^2
ig2, _ = integral(lambda z: (PI * (z - 1) / 2).sin() ** 4, 1, 3)                    # int gamma^2
igp2, _ = integral(lambda z: (PI / 2 * (PI * (z - 1)).sin()) ** 2, 1, 3)            # int gamma'^2
Eb = ibp2 * ig2 + ib2 * igp2
dE = Eb - 15 * PI ** 2 / 32
print('K9 int |grad b|^2 =', Eb.str(20, radius=True), ' minus 15 pi^2/32:', dE.str(5, radius=True))
decide('K9 |int |grad b|^2 - 15 pi^2/32| < 1e-25', abs(dE) < arb(10) ** -25)
is1, _ = integral(lambda z: (PI * (z - 1) / 2).sin() ** 2, 1, 3)
print('K10 int_1^3 sin^2(pi (y-1)/2) dy =', is1.str(20, radius=True))
decide('K10 |int_1^3 sin^2(pi (y-1)/2) dy - 1| < 1e-20', abs(is1 - 1) < arb(10) ** -20)
decide('K10 1/(cosh 3 + 1) > 0.09', 1 / (arb(3).cosh() + 1) > arb('0.09'))
v10 = arb(128) / (15 * PI ** 2) * arb('0.09') ** 2
print('K10 (128/(15 pi^2)) 0.09^2 =', v10.str(20, radius=True))
decide('K10 (128/(15 pi^2)) 0.09^2 > 0.0070', v10 > arb('0.0070'))
decide('K11 imaginary parts of the %d quadratures contain 0 and are < 1e-20' % len(imag_parts),
       len(imag_parts) == 6 and all(imag_ok(im) for im in imag_parts))
decide('N1 control: k_1 > 0.215 is not certified', not (k1 > arb('0.215')))
decide('N2 control: u_K > 0.421 is not certified', not (uK > arb('0.421')))
rN = acb.integral(lambda z, analytic: (PI * (z - 1) / 2).sin() ** 2 / (z.cosh() + 1) + acb(0, 1) * z * arb(10) ** -30,
                  1, 3, rel_tol=TOL)
decide('N3 control: imaginary part 1e-30 x fails the test of K11', not imag_ok(rN.imag))

ok_all = all(results)
print('%d of %d decisions pass' % (sum(results), len(results)))
print('OVERALL constants: %s' % ('PASS' if ok_all else 'FAIL'))
sys.exit(0 if ok_all else 1)
