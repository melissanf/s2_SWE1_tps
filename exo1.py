import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq  # Pour trouver les racines précisément


def f1(x):
   
    return x**3 - 7*x**2 + 14*x - 6

def f2(x):
   
    return np.exp(x) * np.sin(x) - 2

def f3(x):
 
    return 2*x + 3*np.cos(x) - np.exp(x)

def f4(x):
    return x - 2**(-x)

def f5(x):
    return x**2 - 4*x + 4 - np.log(x)

def find_roots(func, x_array, tol=1e-8):

    roots = []
    y = func(x_array)

    for i in range(len(y) - 1):
        # Ignorer les points où la fonction n'est pas définie (NaN/Inf)
        if not (np.isfinite(y[i]) and np.isfinite(y[i+1])):
            continue
        # Changement de signe → il existe une racine dans [x[i], x[i+1]]
        if y[i] * y[i+1] < 0:
            try:
                root = brentq(func, x_array[i], x_array[i+1], xtol=tol)
                roots.append(root)
            except ValueError:
                pass  # brentq peut échouer sur des discontinuités
    return roots


CURVE_COLOR  = 'royalblue'   # Couleur de la courbe
ROOT_COLOR   = 'red'         # Couleur des marqueurs de racines
ROOT_MARKER  = 'o'           # Forme du marqueur
ROOT_SIZE    = 80            # Taille du marqueur
LINEWIDTH    = 2             # Épaisseur du trait


fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle("TP1 — Exercice 1 : Courbes et racines de f(x) = 0",
             fontsize=15, fontweight='bold')

axes_flat = axes.flatten()

ax = axes_flat[0]

x1 = np.linspace(0.3, 5.5, 1000)
y1 = f1(x1)

ax.plot(x1, y1, color=CURVE_COLOR, linewidth=LINEWIDTH,
        label=r'$f(x)=x^3-7x^2+14x-6$')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')  # Axe des x
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')  # Axe des y


roots1 = find_roots(f1, x1)
for r in roots1:
    ax.scatter(r, 0, color=ROOT_COLOR, marker=ROOT_MARKER,
               s=ROOT_SIZE, zorder=5)
    ax.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                xytext=(r + 0.1, 0.5), fontsize=8,
                arrowprops=dict(arrowstyle='->', color='gray'))

ax.set_title('Fonction 1', fontweight='bold')
ax.set_xlabel('x'); ax.set_ylabel('f(x)')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)
ax.set_ylim(-3, 3)

print("=" * 60)
print("FONCTION 1 : f(x) = x³ - 7x² + 14x - 6")
print(f"  Racines trouvées : {[round(r, 5) for r in roots1]}")
for r in roots1:
    print(f"  Encadrement : [{r - 0.5:.2f} , {r + 0.5:.2f}]  →  racine ≈ {r:.6f}")

ax = axes_flat[1]

x2 = np.linspace(-1, 4, 1000)
y2 = f2(x2)

ax.plot(x2, y2, color=CURVE_COLOR, linewidth=LINEWIDTH,
        label=r'$f(x)=e^x\sin x - 2$')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')

roots2 = find_roots(f2, x2)
for r in roots2:
    ax.scatter(r, 0, color=ROOT_COLOR, marker=ROOT_MARKER,
               s=ROOT_SIZE, zorder=5)
    ax.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                xytext=(r + 0.1, 1), fontsize=8,
                arrowprops=dict(arrowstyle='->', color='gray'))

ax.set_title('Fonction 2', fontweight='bold')
ax.set_xlabel('x'); ax.set_ylabel('f(x)')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)
ax.set_ylim(-5, 5)

print("\nFONCTION 2 : f(x) = e^x * sin(x) - 2")
print(f"  Racines trouvées : {[round(r, 5) for r in roots2]}")
for r in roots2:
    print(f"  Encadrement : [{r - 0.5:.2f} , {r + 0.5:.2f}]  →  racine ≈ {r:.6f}")

ax = axes_flat[2]

x3 = np.linspace(-2, 5, 1000)
y3 = f3(x3)

ax.plot(x3, y3, color=CURVE_COLOR, linewidth=LINEWIDTH,
        label=r'$f(x)=2x+3\cos x - e^x$')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')

roots3 = find_roots(f3, x3)
for r in roots3:
    ax.scatter(r, 0, color=ROOT_COLOR, marker=ROOT_MARKER,
               s=ROOT_SIZE, zorder=5)
    ax.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                xytext=(r + 0.1, 1), fontsize=8,
                arrowprops=dict(arrowstyle='->', color='gray'))

ax.set_title('Fonction 3', fontweight='bold')
ax.set_xlabel('x'); ax.set_ylabel('f(x)')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)
ax.set_ylim(-5, 5)

print("\nFONCTION 3 : f(x) = 2x + 3cos(x) - e^x")
print(f"  Racines trouvées : {[round(r, 5) for r in roots3]}")
for r in roots3:
    print(f"  Encadrement : [{r - 0.5:.2f} , {r + 0.5:.2f}]  →  racine ≈ {r:.6f}")

ax = axes_flat[3]

x4 = np.linspace(-1, 2, 1000)
y4 = f4(x4)

ax.plot(x4, y4, color=CURVE_COLOR, linewidth=LINEWIDTH,
        label=r'$f(x)=x - 2^{-x}$')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')

roots4 = find_roots(f4, x4)
for r in roots4:
    ax.scatter(r, 0, color=ROOT_COLOR, marker=ROOT_MARKER,
               s=ROOT_SIZE, zorder=5)
    ax.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                xytext=(r + 0.05, 0.3), fontsize=8,
                arrowprops=dict(arrowstyle='->', color='gray'))

ax.set_title('Fonction 4', fontweight='bold')
ax.set_xlabel('x'); ax.set_ylabel('f(x)')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)

print("\nFONCTION 4 : f(x) = x - 2^(-x)")
print(f"  Racines trouvées : {[round(r, 5) for r in roots4]}")
for r in roots4:
    print(f"  Encadrement : [{r - 0.3:.2f} , {r + 0.3:.2f}]  →  racine ≈ {r:.6f}")


ax = axes_flat[4]
x5 = np.linspace(0.05, 5, 1000)
y5 = f5(x5)

ax.plot(x5, y5, color=CURVE_COLOR, linewidth=LINEWIDTH,
        label=r'$f(x)=x^2-4x+4-\ln x$')
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.axvline(0, color='black', linewidth=0.8, linestyle='--')

roots5 = find_roots(f5, x5)
for r in roots5:
    ax.scatter(r, 0, color=ROOT_COLOR, marker=ROOT_MARKER,
               s=ROOT_SIZE, zorder=5)
    ax.annotate(f'x ≈ {r:.4f}', xy=(r, 0),
                xytext=(r + 0.1, 0.5), fontsize=8,
                arrowprops=dict(arrowstyle='->', color='gray'))

ax.set_title('Fonction 5', fontweight='bold')
ax.set_xlabel('x'); ax.set_ylabel('f(x)')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)
ax.set_ylim(-2, 4)

print("\nFONCTION 5 : f(x) = x² - 4x + 4 - ln(x)")
print(f"  Racines trouvées : {[round(r, 5) for r in roots5]}")
for r in roots5:
    print(f"  Encadrement : [{r - 0.3:.2f} , {r + 0.3:.2f}]  →  racine ≈ {r:.6f}")

# Masquer le 6e sous-graphique (non utilisé)
axes_flat[5].set_visible(False)
# MISE EN PAGE FINALE
plt.tight_layout()
plt.savefig('/mnt/user-data/outputs/TP1_Exo1_Courbes.png', dpi=150,
            bbox_inches='tight')
plt.show()
