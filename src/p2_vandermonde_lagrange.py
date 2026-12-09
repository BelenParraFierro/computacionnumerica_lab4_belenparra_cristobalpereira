"""
Pregunta 2 — Peak de la crecida del Maule con Vandermonde y Lagrange.
Ejecutar desde la raíz del repo:  python src/p2_vandermonde_lagrange.py
"""
from datetime import datetime, timedelta
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RESULTS = Path(__file__).resolve().parent.parent / "results"


# Métodos
def leer_csv(nombre, col_x, col_y):
    """Devuelve dict {x: y}; las celdas vacías (sin dato) se omiten."""
    datos = {}
    with open(DATA / nombre, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila[col_y].strip():
                datos[float(fila[col_x])] = float(fila[col_y])
    return datos


def p_sumar(p, q):
    n = max(len(p), len(q))
    p = p + [0] * (n - len(p))
    q = q + [0] * (n - len(q))
    return [a + b for a, b in zip(p, q)]


def p_mult(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def p_escalar(p, k):
    return [k * a for a in p]


def p_evaluar(p, x):
    r = 0
    for c in reversed(p):  # Horner
        r = r * x + c
    return r


def p_derivar(p):
    return [i * p[i] for i in range(1, len(p))] or [0]


def p_texto(p, dec=4, var="t"):
    """Polinomio como texto, de mayor a menor grado."""
    s = ""
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if abs(c) < 1e-12:
            continue
        signo = "-" if c < 0 else "+"
        mag = f"{abs(c):.{dec}f}"
        t = mag if i == 0 else (f"{mag}{var}" if i == 1 else f"{mag}{var}^{i}")
        s += (("-" if signo == "-" else "") + t) if not s else f" {signo} {t}"
    return s or "0"


def base_lagrange(xs, k):
    """l_k(t) = prod_{i != k} (t - x_i)/(x_k - x_i)."""
    l = [1]
    for i, xi in enumerate(xs):
        if i != k:
            d = xs[k] - xi
            l = p_mult(l, [-xi / d, 1 / d])
    return l


def lagrange(xs, ys):
    P = [0]
    for k in range(len(xs)):
        P = p_sumar(P, p_escalar(base_lagrange(xs, k), ys[k]))
    return P


def denominador_lagrange(xs, k):
    d = 1
    for i, xi in enumerate(xs):
        if i != k:
            d *= xs[k] - xi
    return d


def matriz_vandermonde(xs):
    """Filas [x^n, x^(n-1), ..., x, 1] (mismo orden que la clase)."""
    n = len(xs) - 1
    return [[x ** (n - j) for j in range(n + 1)] for x in xs]


def resolver_gauss(A, b):
    """Eliminación gaussiana con pivoteo parcial + sustitución regresiva."""
    n = len(A)
    M = [list(map(float, A[i])) + [float(b[i])] for i in range(n)]
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(M[i][k]))
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, n):
            m = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] -= m * M[k][j]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def raices_cuadratica(a, b, c):
    disc = b * b - 4 * a * c
    if disc < 0:
        return []
    r = disc ** 0.5
    return sorted([(-b - r) / (2 * a), (-b + r) / (2 * a)])


# leer csv
caudal = leer_csv("caudal_maule.csv", "t_dias", "Q_m3s")
T0 = datetime(2023, 6, 22, 0, 0)   # t = 0 -> 22 jun 2023 00:00 (GMT)


def a_fecha(t):
    f = T0 + timedelta(days=t)
    return f"{f:%d-%m-%Y %H:%M} GMT  ({f - timedelta(hours=4):%d-%m %H:%M} hora Chile, UTC-4)"


def polinomio_vandermonde(S, mostrar=True):
    ys = [caudal[t] for t in S]
    A = matriz_vandermonde(S)
    coef = resolver_gauss(A, ys)          # [a_n, ..., a_1, a_0]
    if mostrar:
        n = len(S) - 1
        nombres = [f"a{n - j}" for j in range(n + 1)]
        print(f"  Sistema AX = B,  X = [{', '.join(nombres)}]^T:")
        for fila, y in zip(A, ys):
            print("   [" + " ".join(f"{v:>4g}" for v in fila) + f" ]  ->  {y:>9.2f}")
        print("  Solución:")
        for nom, c in zip(nombres, coef):
            print(f"    {nom} = {c:.4f}")
    return list(reversed(coef)), ys      # -> [a0, a1, ..., an]


def peak(P, a, b):
    """Raíces de P'(t)=0, elige la que está en [a, b] con P''<0 (máximo)."""
    dP = p_derivar(P)
    d2P = p_derivar(dP)
    if len(dP) == 3:
        raices = raices_cuadratica(dP[2], dP[1], dP[0])
    else:  # P' lineal (grado 2)
        raices = [-dP[0] / dP[1]]
    print(f"  P'(t) = {p_texto(dP)}")
    for r in raices:
        tipo = "máximo" if p_evaluar(d2P, r) < 0 else "mínimo"
        dentro = "dentro" if a <= r <= b else "FUERA"
        print(f"    raíz t = {r:.4f}  ->  P''= {p_evaluar(d2P, r):.4f} ({tipo}), {dentro} de [{a}, {b}]")
    validas = [r for r in raices if a <= r <= b and p_evaluar(d2P, r) < 0]
    return validas[0]


# P2.1
print("\n-- P2.1  Vandermonde 4x4 con S = {0, 1, 2, 3}")
S = [0, 1, 2, 3]
P3, ys = polinomio_vandermonde(S)
print(f"\n  P3(t) = {p_texto(P3)}   [m³/s]")
print("  Verificación en los nodos:",
      ", ".join(f"P3({t})={p_evaluar(P3, t):.2f}" for t in S))
try:  # NumPy solo para VERIFICAR, no para reemplazar el método
    import numpy as np
    ref = np.linalg.solve(np.array(matriz_vandermonde(S), float), np.array(ys))
    print(f"  Verificación NumPy [a3, a2, a1, a0]: {np.round(ref, 4).tolist()}")
except ImportError:
    pass

# P2.2
print("\n-- P2.2  Forma de Lagrange y verificación en t = 2,5")
t = 2.5
suma = 0.0
for k in range(4):
    num = " ".join(f"(t-{x})" if x else "t" for i, x in enumerate(S) if i != k)
    lk = p_evaluar(base_lagrange(S, k), t)
    suma += ys[k] * lk
    print(f"  l{k}(t) = {num} / ({denominador_lagrange(S, k):g})"
          f"   ->  l{k}(2.5) = {lk:.4f}")
print(f"\n  P3(2.5) Lagrange     = {suma:.4f} m³/s")
print(f"  P3(2.5) Vandermonde  = {p_evaluar(P3, t):.4f} m³/s")
PL = lagrange(S, ys)
print(f"  Lagrange expandido: {p_texto(PL)}  (mismo polinomio)")

# P2.3
print("\n-- P2.3  Peak con P3")
t3 = peak(P3, 0, 3)
Q3 = p_evaluar(P3, t3)
print(f"\n  t* = {t3:.4f} días  ->  {a_fecha(t3)}")
print(f"  Qmax = P3(t*) = {Q3:.4f} m³/s")

# P2.4

print("\n-- P2.4  Peak con grado 2, S = {1, 2, 3}")
P2, _ = polinomio_vandermonde([1, 2, 3])
print(f"\n  P2(t) = {p_texto(P2)}   [m³/s]")
t2 = peak(P2, 1, 3)
Q2 = p_evaluar(P2, t2)
print(f"\n  t* = {t2:.4f} días  ->  {a_fecha(t2)}")
print(f"  Qmax = P2(t*) = {Q2:.4f} m³/s")
print(f"\n  Diferencia: Δt = {abs(t3 - t2) * 24:.2f} h,  ΔQ = {abs(Q3 - Q2):.4f} m³/s")
print("  Ambos t* están dentro del rango de sus nodos -> INTERPOLACIÓN.")

# resultados
RESULTS.mkdir(exist_ok=True)
(RESULTS / "p2_resultados.md").write_text(
    "# Pregunta 2\n\n| Resultado | Grado 3 (S={0,1,2,3}) | Grado 2 (S={1,2,3}) |\n"
    "|---|---|---|\n"
    f"| Polinomio | {p_texto(P3)} | {p_texto(P2)} |\n"
    f"| t* [días] | {t3:.4f} | {t2:.4f} |\n"
    f"| Fecha y hora | {a_fecha(t3)} | {a_fecha(t2)} |\n"
    f"| Qmax [m³/s] | {Q3:.4f} | {Q2:.4f} |\n\n"
    f"P3(2,5) Lagrange = {suma:.4f} m³/s; Vandermonde = {p_evaluar(P3, 2.5):.4f} m³/s\n",
    encoding="utf-8")
print("\n  -> results/p2_resultados.md")
