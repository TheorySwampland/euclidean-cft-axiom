"""Exact finite algebra for the four-dimensional crossing ray; run with uv + sympy."""

import sympy as s

z, J, X, Y, parity = s.symbols("z J X Y parity")


def casimir(f):
    return s.factor(z**2 * ((1 - z) * s.diff(f, z, 2) - s.diff(f, z)))


basis = [s.Integer(1)]
polynomial = [s.Integer(0)]
rational = [s.Integer(0)]
p, q = z, z / (1 - z)
for degree in range(4):
    basis.extend([p, q])
    polynomial.extend([J**degree, s.Integer(0)])
    rational.extend([s.Integer(0), J**degree])
    p, q = casimir(p), casimir(q)


def decompose(f):
    coefficient = s.symbols(f"c:{len(basis)}")
    difference = f - sum(c * b for c, b in zip(coefficient, basis))
    numerator = s.together(difference).as_numer_denom()[0]
    solution = s.solve(s.Poly(numerator, z).coeffs(), coefficient, dict=True)[0]
    assert s.factor(difference.subs(solution)) == 0
    return (
        solution[coefficient[0]],
        s.factor(sum(solution[c] * v for c, v in zip(coefficient, polynomial))),
        s.factor(sum(solution[c] * v for c, v in zip(coefficient, rational))),
    )


terms = [(1, 0), (1, 1), (3, 0), (3, 3), (4, 1), (4, 3)]
for relative_parity in (-1, 1):
    coefficient = 0
    vacuum_column = 0
    for a, b in terms:
        f = decompose(z**a / (1 - z)**b)
        g = decompose(z ** (a - 1) / (1 - z)**b)
        fn = parity * f[1].subs(J, X) + f[2].subs(J, X)
        fm = relative_parity * parity * f[1].subs(J, Y) + f[2].subs(J, Y)
        gn = parity * g[1].subs(J, X) + g[2].subs(J, X)
        gm = relative_parity * parity * g[1].subs(J, Y) + g[2].subs(J, Y)
        coefficient += fn * gm - fm * gn
        vacuum_column += fn * g[0] - gn * f[0]
    coefficient = s.rem(s.expand(coefficient), parity**2 - 1, parity)
    if relative_parity == 1:
        assert s.factor(coefficient) == 0
    else:
        odd_n = X * (X * Y - X - Y**2 + 2)
        even_n = Y * (X**2 - X * Y + Y - 2)
        assert s.factor(coefficient.subs(parity, 1) - odd_n) == 0
        assert s.factor(coefficient.subs(parity, -1) - even_n) == 0
        assert s.factor(vacuum_column - (parity + 1)) == 0
        print("n odd:", s.factor(odd_n))
        print("n even:", s.factor(even_n))
        print("m = 0:", s.factor(vacuum_column))
print("All finite rational-function and coefficient identities hold.")
