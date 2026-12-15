"""Lancer avec : python3 test_chaleur.py"""
from math import cos, exp, log, pi, sin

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
    ordre, precedente = None, None
    print("    N   erreur      ordre")
    for N in (20, 40, 80, 160, 320):
        e = erreur(N)
        ordre = log(precedente / e) / log(2) if precedente else None
        print(f"{N:5d}   {e:.3e}   {ordre:.2f}" if ordre else f"{N:5d}   {e:.3e}   -")
        precedente = e
    assert 1.9 < ordre < 2.1, f"ordre attendu : 2, ordre mesure : {ordre:.2f}"
    print("Test reussi : le schema est bien d'ordre 2.")
