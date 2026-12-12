"""
Pregunta 4 — Volumen evacuado por el Maule con Newton-Cotes por bloques.
Ejecutar desde la raíz del repo:  python src/p4_integracion.py
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
H = 86400  # 1 día en segundos


def leer_csv(nombre, col_x, col_y):
    """Devuelve dict {x: y}; las celdas vacías (sin dato) se omiten."""
    datos = {}
    with open(DATA / nombre, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila[col_y].strip():
                datos[float(fila[col_x])] = float(fila[col_y])
    return datos


def newton_cotes(datos, a, b, factor, pesos):
    """
    Aplica una regla cerrada por bloques entre t = a y t = b.
    Cada bloque vale: factor * h * (p0*Q0 + p1*Q1 + ... + pn*Qn)
    """
    n = len(pesos) - 1          # tramos por bloque
    total = 0.0
    for inicio in range(a, b, n):
        suma = sum(p * datos[inicio + i] for i, p in enumerate(pesos))
        bloque = factor * H * suma
        total += bloque
        print(f"  [{inicio:>2}, {inicio + n:>2}]  suma ponderada = {suma:10.4f} m³/s"
              f"  ->  {bloque / 1e6:10.4f} Mm³")
    return total


caudal = leer_csv("caudal_maule.csv", "t_dias", "Q_m3s")

# P4.1
print("\n-- P4.1  Trapecio, 12 tramos:  V_bloque = (h/2)(Q0 + Q1)")
V_trap = newton_cotes(caudal, 0, 12, 1 / 2, [1, 1])
print(f"\n  V trapecio = {V_trap / 1e6:.4f} Mm³")

# P4.2
print("\n-- P4.2  Simpson, 6 bloques:  V_bloque = (h/3)(Q0 + 4Q1 + Q2)")
V_simp = newton_cotes(caudal, 0, 12, 1 / 3, [1, 4, 1])
print(f"\n  V Simpson = {V_simp / 1e6:.4f} Mm³")

# P4.3
print("\n-- P4.3  Simpson 3/8, 4 bloques:  V_bloque = (3h/8)(Q0 + 3Q1 + 3Q2 + Q3)")
V_38 = newton_cotes(caudal, 0, 12, 3 / 8, [1, 3, 3, 1])
print(f"\n  V Simpson 3/8 = {V_38 / 1e6:.4f} Mm³")

# P4.4
print("\n-- P4.4  Newton-Cotes n=4, 3 bloques:  "
      "V_bloque = (2h/45)(7Q0 + 32Q1 + 12Q2 + 32Q3 + 7Q4)")
V_nc4 = newton_cotes(caudal, 0, 12, 2 / 45, [7, 32, 12, 32, 7])
print(f"\n  V Newton-Cotes n=4 = {V_nc4 / 1e6:.4f} Mm³")

# P4.5
print("\n-- P4.5  Exceso respecto del caudal sin temporal")
Q_BASE = 268.15        # m³/s
COLBUN = 1544e6        # m³
V_base = Q_BASE * 12 * H
exceso = V_simp - V_base
porcentaje = exceso / COLBUN * 100
print(f"  V base = {Q_BASE} * 12 * {H} = {V_base / 1e6:.4f} Mm³")
print(f"  Exceso = {V_simp / 1e6:.4f} - {V_base / 1e6:.4f} = {exceso / 1e6:.4f} Mm³")
print(f"  Respecto de Colbún ({COLBUN / 1e6:.0f} Mm³): {porcentaje:.4f} %")


# resultados
RESULTS = DATA.parent / "results"
RESULTS.mkdir(exist_ok=True)
(RESULTS / "p4_resultados.md").write_text(
    "# Pregunta 4\n\n| Regla | Volumen [Mm³] |\n|---|---|\n"
    f"| Trapecio | {V_trap / 1e6:.4f} |\n"
    f"| Simpson | {V_simp / 1e6:.4f} |\n"
    f"| Simpson 3/8 | {V_38 / 1e6:.4f} |\n"
    f"| Newton-Cotes n=4 | {V_nc4 / 1e6:.4f} |\n\n"
    f"Exceso (Simpson - base): {exceso / 1e6:.4f} Mm³ "
    f"({porcentaje:.4f} % de Colbún)\n",
    encoding="utf-8")
print("\n  -> results/p4_resultados.md")