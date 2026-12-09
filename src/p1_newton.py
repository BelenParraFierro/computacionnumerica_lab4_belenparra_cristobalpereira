"""
Pregunta 1 — Recuperar el dato perdido P(48) con interpolación de Newton.
Ejecutar desde la raíz del repo:  python src/p1_newton.py
"""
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


def tabla_diferencias(xs, ys):
    """tabla[j][k] = f[x_k, ..., x_{k+j}]  (sirve para nodos NO equiespaciados)."""
    n = len(xs)
    tabla = [list(ys)]
    for j in range(1, n):
        ant = tabla[-1]
        tabla.append([(ant[k + 1] - ant[k]) / (xs[k + j] - xs[k])
                      for k in range(n - j)])
    return tabla


def newton_progresivo(xs, tabla, x):
    """Diagonal superior: parte desde x0."""
    r, prod = 0.0, 1.0
    for j in range(len(xs)):
        r += tabla[j][0] * prod
        prod *= (x - xs[j])
    return r


def newton_regresivo(xs, tabla, x):
    """Diagonal inferior: parte desde xn hacia atrás."""
    m = len(xs) - 1
    r, prod = 0.0, 1.0
    for j in range(m + 1):
        r += tabla[j][m - j] * prod   # f[x_{m-j}, ..., x_m]
        prod *= (x - xs[m - j])
    return r


def tabla_markdown(xs, tabla, dec=4, var="t", unidad=""):
    n = len(xs)
    enc = f"| k | {var}_k | f[ ] {unidad} | " + " | ".join(f"Orden {j}" for j in range(1, n)) + " |"
    sep = "|" + "---|" * (n + 2)
    filas = [enc, sep]
    for k in range(n):
        celdas = [f"{tabla[j][k]:.{dec}f}" if k < n - j else "" for j in range(n)]
        filas.append(f"| {k} | {xs[k]:g} | " + " | ".join(celdas) + " |")
    return "\n".join(filas)


# leer csv
lluvia = leer_csv("lluvia_talca.csv", "t_h", "P_mm")
S = [39, 42, 45, 51, 54]
ys = [lluvia[t] for t in S]
t = 48
P_REAL = 82.4

# P1.1
print("\n-- P1.1  Tabla de diferencias divididas, S =", S, "(no equiespaciados)")
tabla = tabla_diferencias(S, ys)
md_tabla = tabla_markdown(S, tabla, unidad="[mm]")
print(md_tabla)
print("\nDesarrollo (orden 1):")
for k in range(4):
    print(f"  f[{S[k]},{S[k+1]}] = ({ys[k+1]} - {ys[k]})/({S[k+1]} - {S[k]}) "
          f"= {tabla[1][k]:.4f} mm/h")

# P1.2
print("\n-- P1.2  Elección de fórmula y estimación de P(48)")
d0, dn = abs(t - S[0]), abs(t - S[-1])
print(f"  |48 - x0| = {d0},  |48 - x4| = {dn}  ->  más cerca de x4 = {S[-1]}: "
      "fórmula REGRESIVA")
b = [tabla[j][4 - j] for j in range(5)]  # diagonal inferior
factores = ["", "(t-54)", "(t-54)(t-51)", "(t-54)(t-51)(t-45)",
            "(t-54)(t-51)(t-45)(t-42)"]
N_txt = f"{b[0]:.4f}"
for j in range(1, 5):
    N_txt += f" {'-' if b[j] < 0 else '+'} {abs(b[j]):.6f}{factores[j]}"
print("\n  N(t) = " + N_txt)
print("  (coeficientes de orden alto con 6 decimales para no perder precisión)")

terminos, prod = [], 1.0
for j in range(5):
    terminos.append(b[j] * prod)
    prod *= (t - S[4 - j])
print("\n  Reemplazo en t = 48 (término a término):")
for j, v in enumerate(terminos):
    print(f"    término {j}: {v:+.4f}")
P48_reg = newton_regresivo(S, tabla, t)
P48_prog = newton_progresivo(S, tabla, t)
print(f"\n  P(48) regresiva  = {P48_reg:.4f} mm")
print(f"  P(48) progresiva = {P48_prog:.4f} mm")
print("  -> Mismo resultado: el polinomio de grado <= 4 por 5 nodos es único;\n"
      "     solo cambia el orden en que se suman los términos.")

# P1.3
print("\n-- P1.3  Error estimado agregando el nodo t = 57")
S6 = S + [57]
tabla6 = tabla_diferencias(S6, [lluvia[x] for x in S6])
f5 = tabla6[5][0]
producto = 1.0
for x in S:
    producto *= (t - x)
E_est = f5 * producto
print(f"  P(57) = {lluvia[57]} mm")
print(f"  f[x0,...,x5] = {f5:.8f}")
print(f"  (48-39)(48-42)(48-45)(48-51)(48-54) = {producto:.0f}")
print(f"  Error estimado = {f5:.8f} * {producto:.0f} = {E_est:.4f} mm")
print(f"  (P(48) con 6 nodos = {P48_prog + E_est:.4f} mm)")

# P1.4
print("\n-- P1.4  Comparación con el dato real P(48) = 82,4 mm")
E_real = P_REAL - P48_reg
print(f"  Error real (real - estimado) = {P_REAL} - {P48_reg:.4f} = {E_real:.4f} mm")
print(f"  Error absoluto = {abs(E_real):.4f} mm")
print(f"  Error relativo = {abs(E_real) / P_REAL:.4f} ({abs(E_real) / P_REAL * 100:.2f} %)")
print(f"  Error estimado (P1.3) = {E_est:.4f} mm")
mismo_signo = (E_real > 0) == (E_est > 0)
print(f"  Signo: {'IGUAL' if mismo_signo else 'DISTINTO'}  |  "
      f"razón real/estimado = {E_real / E_est:.4f}")

# resultados
RESULTS.mkdir(exist_ok=True)
(RESULTS / "p1_resultados.md").write_text(
    "# Pregunta 1\n\n## Tabla de diferencias divididas\n\n" + md_tabla +
    f"\n\n| Resultado | Valor |\n|---|---|\n"
    f"| P(48) regresiva | {P48_reg:.4f} mm |\n"
    f"| P(48) progresiva | {P48_prog:.4f} mm |\n"
    f"| f[x0..x5] | {f5:.8f} |\n"
    f"| Error estimado | {E_est:.4f} mm |\n"
    f"| Error real | {E_real:.4f} mm |\n"
    f"| Error relativo | {abs(E_real) / P_REAL * 100:.2f} % |\n",
    encoding="utf-8")
print("\n  -> results/p1_resultados.md")
