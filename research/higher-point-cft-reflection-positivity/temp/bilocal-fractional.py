"""Finite identities for the fractional-power bilocal comparison."""

import sympy as sp

A, B, r = sp.symbols("A B r", positive=True)
a, b, Delta = sp.symbols("a b Delta", real=True)
p, lam = sp.symbols("p lam", real=True)
theta = sp.symbols("theta", positive=True)
c = sp.symbols("c", real=True)

# Divided-difference formula on rho = A+B-2s = 0.
null_hp = (
    (A ** (a - 1) + B ** (a - 1)) * (A ** (1 - a) - B ** (1 - a))
    + (A ** (-a) + B ** (-a)) * (A**a - B**a)
)
null_target = (A - B) * (A ** (-a) * B ** (a - 1) + A ** (a - 1) * B ** (-a))
assert sp.simplify(sp.powsimp(sp.expand(null_hp - null_target), force=True)) == 0

# Axisymmetric S^3 eigenvalue and its two harmonic radial branches.
f = sp.sin(p * theta) / sp.sin(theta)
angular = sp.diff(f, theta, 2) + 2 * sp.cot(theta) * sp.diff(f, theta)
assert sp.trigsimp(angular + (p**2 - 1) * f) == 0
radial_factor = lam * (lam + 2) - (p**2 - 1)
assert sp.expand(radial_factor.subs(lam, p - 1)) == 0
assert sp.expand(radial_factor.subs(lam, -p - 1)) == 0

# Cylinder normalization: q = 1-2rc+r^2 = 2r(cosh(tau)-c).
U = r ** (2 * a - 2) + r ** (-2 * a)
q = 1 - 2 * r * c + r**2
lhs = r**2 * U / q
rhs = (r ** (2 * a - 1) + r ** (1 - 2 * a)) / (q / r)
assert sp.simplify(sp.powsimp(lhs - rhs, force=True)) == 0

# Forced norm in the scalar Laplacian-descendant direction.
gamma = 1 + b
laplacian_overlap = 4 * gamma * (gamma - 1)
laplacian_norm = 32 * Delta * (Delta - 1)
forced_weight = sp.factor(laplacian_overlap**2 / laplacian_norm)
assert sp.simplify(forced_weight - b**2 * (1 + b) ** 2 / (2 * Delta * (Delta - 1))) == 0
print("Null-cone divided-difference identity: proved")
print("Separate harmonic radial branches: proved")
print("Cylinder normalization: proved")
print("Forced scalar descendant weight / |C|^2:", forced_weight)
