"""
Pregunta 5 — Volumen llovido sobre Talca y lluvia diaria.
Ejecutar desde la raíz del repo:  python src/p5_volumenes.py
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def leer_csv(nombre, col_x, col_y):
    """Devuelve dict {x: y}; las celdas vacías (sin dato) se omiten."""
    datos = {}
    with open(DATA / nombre, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila[col_y].strip():
                datos[float(fila[col_x])] = float(fila[col_y])
    return datos


def lagrange(datos, nodos, t):
    """Valor en t del polinomio que pasa por los nodos (mismo de P1)."""
    total = 0.0
    for xk in nodos:
        lk = 1.0
        for xi in nodos:
            if xi != xk:
                lk *= (t - xi) / (xk - xi)
        total += datos[xk] * lk
    return total


lluvia = leer_csv("lluvia_talca.csv", "t_h", "P_mm")

# P5.1
print("\n-- P5.1  Volumen total sobre Talca en 4 días")
AREA_M2 = 232 * 1_000_000      # 232 km² en m²
PISCINA = 2500                 # m³
lamina = lluvia[96] / 1000     # mm -> m
volumen = lamina * AREA_M2
print(f"  V = {lamina:.4f} m * {AREA_M2} m² = {volumen:.4f} m³")
print(f"  Piscinas = {volumen:.4f} / {PISCINA} = {volumen / PISCINA:.4f}")

# P5.2
print("\n-- P5.2  Lluvia caída el 23 y el 24 de junio")
P48_est = lagrange(lluvia, [39, 42, 45, 51, 54], 48)
P48_real = 82.4
for nombre, p48 in [("estimado", P48_est), ("real", P48_real)]:
    dia23 = p48 - lluvia[24]
    dia24 = lluvia[72] - p48
    print(f"  P(48) {nombre} = {p48:.4f} mm")
    print(f"    23 jun = {p48:.4f} - {lluvia[24]} = {dia23:.4f} mm")
    print(f"    24 jun = {lluvia[72]} - {p48:.4f} = {dia24:.4f} mm")

cambio = P48_real - P48_est
print(f"  Cambio al usar el dato real: 23 jun {cambio:+.4f} mm, "
      f"24 jun {-cambio:+.4f} mm")


# resultados
RESULTS = DATA.parent / "results"
RESULTS.mkdir(exist_ok=True)
(RESULTS / "p5_resultados.md").write_text(
    "# Pregunta 5\n\n"
    f"Volumen sobre Talca: {volumen:.4f} m³ "
    f"({volumen / PISCINA:.4f} piscinas olímpicas)\n\n"
    "| P(48) [mm] | 23 jun [mm] | 24 jun [mm] |\n|---|---|---|\n"
    f"| estimado: {P48_est:.4f} | {P48_est - lluvia[24]:.4f} "
    f"| {lluvia[72] - P48_est:.4f} |\n"
    f"| real: {P48_real:.4f} | {P48_real - lluvia[24]:.4f} "
    f"| {lluvia[72] - P48_real:.4f} |\n",
    encoding="utf-8")
print("\n  -> results/p5_resultados.md")