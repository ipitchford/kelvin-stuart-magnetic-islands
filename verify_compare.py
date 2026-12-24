"""Compare the outputs of a verify.sh run with the reference outputs.

Usage (called by verify.sh):
    python -I verify_compare.py --bundle BUNDLE --work WORK --mode quick|full
    python -I verify_compare.py --selftest      (synthetic controls of the rules below; exit 0 if all behave)

For every run of the mode, listed in BUNDLE/verify_runs.txt, the standard output
WORK/<folder>/logs/<name>.out and the exit status WORK/status/<name>.status are compared with the
reference output BUNDLE/<folder>/expected/<name>.out and the expected exit status.

Rules (both outputs are read as text; lines starting with TIME are timings and are ignored):
  * the exit status must equal the expected one (0 for every run in this package);
  * a certificate run (kind cert) must print no line starting with FAIL and must end its verdicts
    with a line starting with OVERALL that ends with PASS;
  * the two outputs must have the same lines once every number is masked, so every verdict, label
    and key is identical, line by line, and no line is added or lost;
  * numbers are then compared token by token:
      - a ball [c +/- r] is a computed enclosure: it must intersect the reference ball, and its radius
        may exceed the reference radius at most tenfold;
      - in the floating-point illustrations (kind float), a decimal printed immediately after '= ' is a
        computed value: it may differ from the reference by one unit in the last printed digit or by a
        relative 1e-3 (the scripts never print a parameter or a threshold after '= ');
      - every other number (integers, fractions p/q, decimals in labels, thresholds, parameters and
        inequalities, and every non-ball number of a certificate run) must be textually identical.
Exact arithmetic (fractions) is used for the tolerant comparisons; a number that does not parse never
matches.  Exit status: 0 if every run matches, 1 on any mismatch, 2 on a setup error.
"""
import argparse
import os
import re
import sys
from fractions import Fraction

NUMBER = re.compile(r"""
      (?P<ball>\[\s*(?:(?P<bc>[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?)\s*)?\+/-\s*(?P<br>\d+(?:\.\d+)?(?:e[-+]?\d+)?)\s*\])
    | (?<![A-Za-z_.\d])(?P<num>-?\d+(?:/\d+|\.\d+(?:e[-+]?\d+)?|e[-+]?\d+)?)
""", re.X)


def tokens(line):
    """Return (masked line, list of (kind, text, preceding text))."""
    out, toks, pos = [], [], 0
    for m in NUMBER.finditer(line):
        out.append(line[pos:m.start()])
        if m.group('ball'):
            toks.append(('ball', (m.group('bc') or '0', m.group('br')), line[:m.start()]))
            out.append('<ball>')
        else:
            t = m.group('num')
            kind = 'rat' if '/' in t else ('dec' if ('.' in t or 'e' in t) else 'int')
            toks.append((kind, t, line[:m.start()]))
            out.append('<' + kind + '>')
        pos = m.end()
    out.append(line[pos:])
    return ''.join(out), toks


def last_place(t):
    """One unit in the last printed digit of a decimal string, as a Fraction."""
    mant, _, exp = t.lower().partition('e')
    digits = len(mant.split('.')[1]) if '.' in mant else 0
    return Fraction(10) ** ((int(exp) if exp else 0) - digits)


def compare_token(kind, a, b, run_kind, before):
    """True if the token a (new run) matches b (reference); before is the text of the line before a."""
    try:
        if kind == 'ball':
            ca, ra = Fraction(a[0]), Fraction(a[1])
            cb, rb = Fraction(b[0]), Fraction(b[1])
            return ca - ra <= cb + rb and cb - rb <= ca + ra and ra <= 10 * rb
        if kind == 'dec' and run_kind == 'float' and before.endswith('= '):
            fa, fb = Fraction(a), Fraction(b)
            tol = max(last_place(a), last_place(b), Fraction(1, 1000) * max(abs(fa), abs(fb)))
            return abs(fa - fb) <= tol
        return a == b
    except (ValueError, ZeroDivisionError):
        return False


def read_lines(path):
    with open(path, encoding='utf-8') as f:
        return [ln.rstrip('\n') for ln in f if not ln.startswith('TIME')]


def compare_run(name, kind, new_path, ref_path):
    """Return a list of problems (empty if the run matches)."""
    problems = []
    new, ref = read_lines(new_path), read_lines(ref_path)
    if kind == 'cert':
        if any(ln.startswith('FAIL') for ln in new):
            problems.append('the output contains FAIL lines')
        overall = [ln for ln in new if ln.startswith('OVERALL')]
        if not overall or not overall[-1].rstrip().endswith('PASS'):
            problems.append('no final OVERALL ... PASS line')
    if len(new) != len(ref):
        problems.append(f'{len(new)} lines against {len(ref)} in the reference (TIME lines excluded)')
    for i, (ln_new, ln_ref) in enumerate(zip(new, ref), 1):
        m_new, t_new = tokens(ln_new)
        m_ref, t_ref = tokens(ln_ref)
        if m_new != m_ref or len(t_new) != len(t_ref):
            problems.append(f'line {i}: text differs\n      new: {ln_new}\n      ref: {ln_ref}')
        else:
            for (k, a, before), (_, b, _) in zip(t_new, t_ref):
                if not compare_token(k, a, b, kind, before):
                    problems.append(f'line {i}: {k} {a} does not match {b}\n      new: {ln_new}\n      ref: {ln_ref}')
                    break
        if len(problems) >= 8:
            problems.append('(further differences not listed)')
            break
    return problems


def line_matches(new, ref, run_kind):
    """True if one output line matches its reference line under the rules above."""
    m_new, t_new = tokens(new)
    m_ref, t_ref = tokens(ref)
    if m_new != m_ref or len(t_new) != len(t_ref):
        return False
    return all(compare_token(k, a, b, run_kind, before) for (k, a, before), (_, b, _) in zip(t_new, t_ref))


SELFTEST = [  # (run kind, new line, reference line, should match)
    ('cert', 'K7 k_1 > 0.2      PASS', 'K7 k_1 > 0.2      PASS', True),
    ('cert', 'K7 k_1 > 0.1      PASS', 'K7 k_1 > 0.2      PASS', False),             # weakened threshold
    ('cert', 'K8 x > 0.033      PASS', 'K8 x > 0.034      PASS', False),
    ('cert', 'K2 2 sinh^2(1/4) > 1/16  PASS', 'K2 2 sinh^2(1/4) > 1/16  PASS', True),
    ('cert', 'K2 2 sinh^2(1/4) > 1/15  PASS', 'K2 2 sinh^2(1/4) > 1/16  PASS', False),
    ('cert', 'K7 k_1 > 0.2      FAIL', 'K7 k_1 > 0.2      PASS', False),             # changed verdict
    ('cert', 'K7 k_1 = [0.2147702589 +/- 3.29e-21]', 'K7 k_1 = [0.2147702589 +/- 3.29e-21]', True),
    ('cert', 'K7 k_1 = [0.2147702589 +/- 3.29e-19]', 'K7 k_1 = [0.2147702589 +/- 3.29e-21]', False),  # wide ball
    ('cert', 'K7 k_1 = [0.2147702590 +/- 1e-21]', 'K7 k_1 = [0.2147702589 +/- 3.29e-21]', False),     # disjoint
    ('cert', 'K7 k_1 = 0.2147702590', 'K7 k_1 = 0.2147702589', False),               # no tolerance in cert runs
    ('float', '(1) E = 85.92390164, |Q| < 1e-8: True', '(1) E = 85.92390170, |Q| < 1e-8: True', True),
    ('float', '(1) E = 86.10000000, |Q| < 1e-8: True', '(1) E = 85.92390170, |Q| < 1e-8: True', False),
    ('float', '(1) E = 85.92390164, |Q| < 1e-6: True', '(1) E = 85.92390164, |Q| < 1e-8: True', False),
    ('float', '(1) E = 85.92390164, |Q| < 1e-8: False', '(1) E = 85.92390164, |Q| < 1e-8: True', False),
    ('float', 'parameters eps 0.9505, alpha 0.500000', 'parameters eps 0.9500, alpha 0.500000', False),
    ('float', '(2) level C 0.24001 (period = 1.5528)', '(2) level C 0.24000 (period = 1.5528)', False),
    ('float', '(2) level C 0.24000 (period = 1.5529)', '(2) level C 0.24000 (period = 1.5528)', True),
    ('float', '(5) delta = delta_0/3: ok', '(5) delta = delta_0/10: ok', False),
    ('float', '(H1) L   20: x', '(H1) L   10: x', False),
]


def selftest():
    bad = 0
    for i, (kind, new, ref, want) in enumerate(SELFTEST, 1):
        got = line_matches(new, ref, kind)
        ok = got == want
        bad += not ok
        print('selftest %2d (%s, should %s): %s' % (i, kind, 'match' if want else 'not match', 'PASS' if ok else 'FAIL'))
    print('OVERALL selftest: %s (%d cases)' % ('PASS' if bad == 0 else 'FAIL', len(SELFTEST)))
    return 0 if bad == 0 else 1


def main():
    if sys.argv[1:] == ['--selftest']:
        return selftest()
    ap = argparse.ArgumentParser()
    ap.add_argument('--bundle', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--mode', required=True, choices=('quick', 'full'))
    args = ap.parse_args()
    runs = []
    try:
        with open(os.path.join(args.bundle, 'verify_runs.txt'), encoding='utf-8') as f:
            for ln in f:
                parts = ln.split()
                if not parts or parts[0].startswith('#'):
                    continue
                name, folder, kind, expect, modes = parts[:5]
                if args.mode in modes.split(','):
                    runs.append((name, folder, kind, expect))
    except OSError as e:
        print(f'setup error: {e}')
        return 2
    if not runs:
        print('setup error: no runs selected')
        return 2
    bad = 0
    print(f'comparison ({args.mode}): {len(runs)} runs')
    for name, folder, kind, expect in runs:
        new_path = os.path.join(args.work, folder, 'logs', name + '.out')
        ref_path = os.path.join(args.bundle, folder, 'expected', name + '.out')
        st_path = os.path.join(args.work, 'status', name + '.status')
        if not (os.path.isfile(new_path) and os.path.isfile(ref_path) and os.path.isfile(st_path)):
            print(f'MISMATCH {name}: missing output, reference or status file')
            bad += 1
            continue
        with open(st_path, encoding='utf-8') as f:
            status = f.read().strip()
        problems = []
        want = '0' if expect == 'ok' else None
        if want is not None and status != want:
            problems.append(f'exit status {status}, expected {want}')
        if want is None and status == '0':
            problems.append('exit status 0, expected nonzero')
        problems += compare_run(name, kind, new_path, ref_path)
        if problems:
            bad += 1
            print(f'MISMATCH {name} ({kind}, exit {status}):')
            for p in problems:
                print('   ', p)
        else:
            n = len(read_lines(ref_path))
            print(f'MATCH {name} ({kind}, exit {status}, {n} lines)')
    if bad:
        print(f'OVERALL verify: FAIL ({bad} of {len(runs)} runs do not match)')
        return 1
    print(f'OVERALL verify: PASS ({len(runs)} of {len(runs)} runs match)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
