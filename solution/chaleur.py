"""Equation de la chaleur 1D : u_t = u_xx + f(x, t) sur [0, 1].

Differences finies centrees en espace, Crank-Nicolson en temps.
Python pur, aucun paquet a installer.
"""


def resoudre(f, gauche, droite, u0, N, T=1.0):
    """Renvoie (x, u) a l'instant T, avec N intervalles et dt = dx."""
    dx = 1.0 / N
    M = round(T / dx)
    dt = T / M
    r = dt / (2 * dx**2)
    x = [i * dx for i in range(N + 1)]
    u = [u0(xi) for xi in x]

    for n in range(M):
        t, t1 = n * dt, (n + 1) * dt
        b = []
        for i in range(1, N):
            explicite = r * u[i - 1] + (1 - 2 * r) * u[i] + r * u[i + 1]
            source = dt * (f(x[i], t) + f(x[i], t1)) / 2
            b.append(explicite + source)
        b[0] += r * gauche(t1)
        b[-1] += r * droite(t1)
        u = [gauche(t1)] + tridiagonal(-r, 1 + 2 * r, -r, b) + [droite(t1)]
    return x, u


def tridiagonal(a, d, c, b):
    """Algorithme de Thomas pour une matrice tridiagonale a coefficients constants."""
    n = len(b)
    cp, bp = [0.0] * n, [0.0] * n
    cp[0], bp[0] = c / d, b[0] / d
    for i in range(1, n):
        m = d - a * cp[i - 1]
        cp[i] = c / m
        bp[i] = (b[i] - a * bp[i - 1]) / m
    x = [0.0] * n
    x[-1] = bp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = bp[i] - cp[i] * x[i + 1]
    return x
