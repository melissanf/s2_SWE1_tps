import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 2*x*np.cos(2*x) - (x + 1)**2

def dichotomie(f, a, b, tol=1e-5):
    rows = []
    n = 0
    while (b - a) / 2 > tol:
        m = (a + b) / 2
        err = (b - a) / 2
        rows.append((n, a, b, m, err))
        if f(a) * f(m) < 0:
            b = m
        else:
            a = m
        n += 1
    m = (a + b) / 2
    rows.append((n, a, b, m, (b - a) / 2))
    return m, rows

# ── 1. Graphe de f ────────────────────────────────────────────────────────────
x = np.linspace(-4, 1, 1000)
y = f(x)

plt.figure(figsize=(9, 4))
plt.plot(x, y, color='royalblue', lw=2, label=r'$f(x)=2x\cos(2x)-(x+1)^2$')
plt.axhline(0, color='k', lw=0.8, ls='--')
plt.axvline(0, color='k', lw=0.8, ls='--')
plt.title("Exercice 3 — Graphe de f"); plt.xlabel('x'); plt.ylabel('f(x)')
plt.legend(); plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/TP1_Exo3_Graphe.png', dpi=150, bbox_inches='tight')
plt.show()

# ── 2. Nombre de racines ──────────────────────────────────────────────────────
print("Graphiquement, f admet 2 racines : une dans [-3,-2] et une dans [-1,0]\n")

# ── 3 & 4. Dichotomie sur les deux intervalles ────────────────────────────────
intervalles = [(-3, -2), (-1, 0)]

for (a, b) in intervalles:
    racine, tableau = dichotomie(f, a, b, tol=1e-5)

    print(f"{'='*72}")
    print(f"Intervalle [{a}, {b}]  →  racine ≈ {racine:.6f}")
    print(f"{'='*72}")
    print(f"{'Iter':>5} {'a':>12} {'b':>12} {'m=(a+b)/2':>14} {'Erreur':>14}")
    print(f"{'-'*72}")
    for row in tableau:
        n, ai, bi, mi, ei = row
        print(f"{n:>5} {ai:>12.7f} {bi:>12.7f} {mi:>14.7f} {ei:>14.2e}")
    print()

# ── 5. Visualisation des convergences ────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Exercice 3 — Convergence de la dichotomie", fontweight='bold')

colors = ['royalblue', 'darkorange']

for idx, (a, b) in enumerate(intervalles):
    _, tableau = dichotomie(f, a, b, tol=1e-5)
    iters  = [r[0] for r in tableau]
    errors = [r[4] for r in tableau]
    mids   = [r[3] for r in tableau]

    ax = axes[idx]
    ax.semilogy(iters, errors, color=colors[idx], marker='o', ms=4, lw=1.5)
    ax.set_title(f'Intervalle [{a}, {b}]')
    ax.set_xlabel('Itération'); ax.set_ylabel('Erreur (échelle log)')
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/TP1_Exo3_Convergence.png', dpi=150, bbox_inches='tight')
plt.show()