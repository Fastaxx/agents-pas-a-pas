"""Lancer avec : python3 test_chaleur.py"""
from math import cos, exp, pi, sin

from chaleur import resoudre


def exacte(x, t):
    return cos(t) * sin(pi * x) + x**2 * exp(-t)


def source(x, t):
    """f = u_t - u_xx, calculee a la main a partir de la solution exacte."""
    return (pi**2 * cos(t) - sin(t)) * sin(pi * x) - (x**2 + 2) * exp(-t)


def erreur(N):
    x, u = resoudre(
        source,
        gauche=lambda t: exacte(0, t),
        droite=lambda t: exacte(1, t),
        u0=lambda x: exacte(x, 0),
        N=N,
    )
    return max(abs(ui - exacte(xi, 1.0)) for xi, ui in zip(x, u))


if __name__ == "__main__":
    e = erreur(20)
    print(f"erreur maximale, N = 20 : {e:.2e}")
    assert e < 1e-2, "erreur superieure a 1 %"
    print("Test reussi.")
