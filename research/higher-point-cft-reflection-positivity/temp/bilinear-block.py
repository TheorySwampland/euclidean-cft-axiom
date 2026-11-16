"""Finite rational derivation of the d=4 free-bilinear block coefficients."""

import sympy as sp

z = sp.symbols("z")
X, Y, s, t, N = sp.symbols("X Y s t N", nonzero=True)
a = z / (1 - z)


def casimir(f):
    return sp.factor(z**2 * ((1 - z) * sp.diff(f, z, 2) - sp.diff(f, z)))


identities = {
    "z^2 = -D z": z**2 + casimir(z),
    "z^2/(1-z)^2 = D a": z**2 / (1 - z) ** 2 - casimir(a),
    "z/(1-z)^2 = (1+D) a": z / (1 - z) ** 2 - a - casimir(a),
    "z^2/(1-z) = a-z": z**2 / (1 - z) - a + z,
}
for name, difference in identities.items():
    assert sp.factor(difference) == 0, name

# Entries are the k_0 coefficient and the k_{2n}/B_n coefficient.
coefficients = {
    (1, 0): (0, s),
    (1, 1): (0, 1),
    (2, 0): (0, -s * X),
    (2, 1): (0, 1 - s),
    (2, 2): (0, X),
    (0, 0): (1, 0),
    (0, 1): (1, 1),
    (1, 2): (0, 1 + X),
}


def coefficient(terms, zero_second_index=False):
    total = 0
    for power, pole in terms:
        f0, fn = coefficients[power, pole]
        q0, qn = coefficients[power - 1, pole]
        if zero_second_index:
            total += fn * q0 - qn * f0
        else:
            fm = sp.sympify(fn).subs({X: Y, s: t}, simultaneous=True)
            qm = sp.sympify(qn).subs({X: Y, s: t}, simultaneous=True)
            total += fn * qm - qn * fm
    return sp.factor(total)


r_terms = [(1, 0), (1, 1), (2, 1)]
g_terms = [(2, 0), (2, 2)]
r0 = coefficient(r_terms, True)
g0 = coefficient(g_terms, True)
r = coefficient(r_terms)
g = coefficient(g_terms)
assert sp.expand(r0 - (s + 1)) == 0
assert g0 == 0
assert sp.expand(r - (t - s)) == 0
assert sp.expand(g - (1 - s * t) * (X - Y)) == 0

opposite = sp.factor((g + 4 * r / N).subs(t, -s))
odd_even = sp.factor(opposite.subs(s, 1))
even_odd = sp.factor(opposite.subs(s, -1))
assert sp.expand(odd_even - 2 * (X - Y - 4 / N)) == 0
assert sp.expand(even_odd - 2 * (X - Y + 4 / N)) == 0
B = lambda n: sp.factorial(n - 1) ** 2 / sp.factorial(2 * n - 2)
c32 = sp.factor(B(3) * B(2) * odd_even.subs({X: 6, Y: 2}))
assert sp.expand(c32 - sp.Rational(2, 3) * (1 - 1 / N)) == 0

print("Finite rational identities: proved")
print("R_2 coefficient / (B_n B_m):", r)
print("G_2 coefficient / (B_n B_m):", g)
print("F_N coefficient, n odd / (B_n B_m):", odd_even)
print("F_N coefficient, n even / (B_n B_m):", even_odd)
print("Delta=6, ell=0 coefficient:", c32)
