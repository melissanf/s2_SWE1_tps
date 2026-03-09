import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

def find_intersections(f, g, x_array):
    h = lambda x: f(x) - g(x)
    y = h(x_array)
    roots = []
    for i in range(len(y) - 1):
        if not (np.isfinite(y[i]) and np.isfinite(y[i+1])):
            continue
        if y[i] * y[i+1] < 0:
            try:
                roots.append(brentq(h, x_array[i], x_array[i+1]))
            except ValueError:
                pass
    return roots

equations = [
    {
        'f': lambda x: x**2 - 1,
        'g': lambda x: np.log(x),
        'h': lambda x: x**2 - 1 - np.log(x),
        'x': np.linspace(0.05, 3, 1000),
        'labels': (r'$y = x^2 - 1$', r'$y = \ln(x)$', r'$f(x) = x^2 - 1 - \ln(x)$'),
        'title': r'$x^2 - 1 = \ln(x)$'
    },
    {
        'f': lambda x: 2 * np.exp(-x),
        'g': lambda x: 1/(x+2) + 1/(x+1),
        'h': lambda x: 2*np.exp(-x) - 1/(x+2) - 1/(x+1),
        'x': np.linspace(-0.9, 4, 2000),
        'labels': (r'$y = 2e^{-x}$', r'$y = \frac{1}{x+2}+\frac{1}{x+1}$', r'$f(x) = 2e^{-x} - \frac{1}{x+2} - \frac{1}{x+1}$'),
        'title': r'$2e^{-x} = \frac{1}{x+2}+\frac{1}{x+1}$'
    },
    {
        'f': lambda x: np.cos(x),
        'g': lambda x: x**2 + x,
        'h': lambda x: np.cos(x) - x**2 - x,
        'x': np.linspace(-2, 2, 1000),
        'labels': (r'$y = \cos(x)$', r'$y = x^2 + x$', r'$f(x) = \cos(x) - x^2 - x$'),
        'title': r'$\cos(x) = x^2 + x$'
    },
    {
        'f': lambda x: np.exp(x) - 2,
        'g': lambda x: np.cos(np.exp(x) - 2),
        'h': lambda x: (np.exp(x) - 2) - np.cos(np.exp(x) - 2),
        'x': np.linspace(-1, 2, 1000),
        'labels': (r'$y = e^x - 2$', r'$y = \cos(e^x - 2)$', r'$f(x) = (e^x-2) - \cos(e^x-2)$'),
        'title': r'$e^x - 2 = \cos(e^x - 2)$'
    },
    {
        'f': lambda x: x,
        'g': lambda x: (6*x - 4)**0.2,
        'h': lambda x: x - (6*x - 4)**0.2,
        'x': np.linspace(0.68, 5, 1000),
        'labels': (r'$y = x$', r'$y = \sqrt[5]{6x-4}$', r'$f(x) = x - \sqrt[5]{6x-4}$'),
        'title': r'$x = \sqrt[5]{6x-4}$'
    },
]

fig, axes = plt.subplots(5, 2, figsize=(14, 22))
fig.suptitle("TP1 — Exercice 2", fontsize=14, fontweight='bold')

for i, eq in enumerate(equations):
    x = eq['x']
    f, g, h = eq['f'], eq['g'], eq['h']

    yf = f(x)
    yg = g(x)
    yh = h(x)

    roots = find_intersections(f, g, x)

    # Sous-fenêtre 1 : les 2 courbes
    ax1 = axes[i][0]
    ax1.plot(x, np.clip(yf, -10, 10), color='royalblue', lw=2, label=eq['labels'][0])
    ax1.plot(x, np.clip(yg, -10, 10), color='darkorange', lw=2, label=eq['labels'][1])
    ax1.axhline(0, color='k', lw=0.7, ls='--')
    ax1.axvline(0, color='k', lw=0.7, ls='--')
    for r in roots:
        ax1.scatter(r, f(r), color='red', zorder=5, s=60)
        ax1.annotate(f'({r:.3f}, {f(r):.3f})', xy=(r, f(r)),
                     xytext=(r+0.1, f(r)+0.3), fontsize=7,
                     arrowprops=dict(arrowstyle='->', color='gray'))
    ax1.set_title(eq['title'], fontsize=10)
    ax1.legend(fontsize=8); ax1.grid(True, alpha=0.3)
    ax1.set_ylim(-4, 4)

    # Sous-fenêtre 2 : f(x) = f - g
    ax2 = axes[i][1]
    ax2.plot(x, np.clip(yh, -10, 10), color='seagreen', lw=2, label=eq['labels'][2])
    ax2.axhline(0, color='k', lw=0.7, ls='--')
    ax2.axvline(0, color='k', lw=0.7, ls='--')
    for r in roots:
        ax2.scatter(r, 0, color='red', zorder=5, s=60)
        ax2.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                     xytext=(r+0.05, 0.3), fontsize=7,
                     arrowprops=dict(arrowstyle='->', color='gray'))
    ax2.set_title(eq['labels'][2], fontsize=9)
    ax2.legend(fontsize=8); ax2.grid(True, alpha=0.3)
    ax2.set_ylim(-4, 4)

plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/TP1_Exo2_Courbes.png', dpi=150, bbox_inches='tight')
plt.show()