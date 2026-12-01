# SPDX-License-Identifier: MIT
"""Compare a regenerated JSON output with the shipped one under the declared policy.

usage: compare_results.py NEW.json SHIPPED.json exact|tolerant

The top-level "environment" field (interpreter and package versions) is excluded: it describes the machine, not the
mathematics, and differs between macOS and Linux runners. In mode "exact" every other value must be equal. In mode
"tolerant" floating-point numbers must agree to 1e-9 (math.isclose with rel_tol=1e-9 and abs_tol=1e-9, the
tolerance declared in numerics.py); strings, integers, booleans and the structure must be equal. Exit 1 on any
difference. No assert statements: the checks stay active under python -O.
"""
import json
import math
import sys

TOL = 1e-9


def walk(a, b, path, tolerant, bad):
    if isinstance(a, dict) and isinstance(b, dict):
        if sorted(a) != sorted(b):
            bad.append(f'{path}: keys differ')
            return
        for k in a:
            walk(a[k], b[k], f'{path}.{k}', tolerant, bad)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            bad.append(f'{path}: lengths differ')
            return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f'{path}[{i}]', tolerant, bad)
    elif tolerant and isinstance(a, float) and isinstance(b, float):
        if not math.isclose(a, b, rel_tol=TOL, abs_tol=TOL):
            bad.append(f'{path}: {a!r} vs {b!r}')
    elif type(a) is not type(b) or a != b:
        bad.append(f'{path}: {a!r} vs {b!r}')


def main():
    new, old, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode not in ('exact', 'tolerant'):
        sys.exit('mode must be exact or tolerant')
    a, b = json.load(open(new)), json.load(open(old))
    for d in (a, b):
        d.pop('environment', None)
    bad = []
    walk(a, b, '$', mode == 'tolerant', bad)
    if a.get('status') != 'PASS':
        bad.append('regenerated status is not PASS')
    if bad:
        print('FAIL', new, *bad[:20], sep='\n  ')
        sys.exit(1)
    print(f'match ({mode}; environment field excluded): {new}')


if __name__ == '__main__':
    main()
