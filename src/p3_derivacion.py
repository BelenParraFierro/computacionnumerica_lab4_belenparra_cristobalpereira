"""
Pregunta 3 — Tasas de variación con la fórmula de 3 puntos central.
Ejecutar desde la raíz del repo:  python src/p3_derivacion.py
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
RESULTS = Path(__file__).resolve().parent.parent / "results"


def leer_csv(nombre, col_x, col_y):
    """Devuelve dict {x: y}; las celdas vacías (sin dato) se omiten."""
    datos = {}
    with open(DATA / nombre, encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            if fila[col_y].strip():
                datos[float(fila[col_x])] = float(fila[col_y])
    return datos


def derivada_central(datos, t, h):
    return (datos[t + h] - datos[t - h]) / (2 * h)


lluvia = leer_csv("lluvia_talca.csv", "t_h", "P_mm")

# P3.1
print("\n-- P3.1  Intensidad de la lluvia, fórmula central con h = 3 h")
h = 3
intensidad = {}
for t in [6, 18, 30, 54, 78]:
    intensidad[t] = derivada_central(lluvia, t, h)
    print(f"  P'({t}) = ({lluvia[t + h]} - {lluvia[t - h]}) / (2*{h}) "
          f"= {intensidad[t]:.4f} mm/h")

t_max = max(intensidad, key=intensidad.get)
print(f"\n  Mayor intensidad: t = {t_max} h  ->  {intensidad[t_max]:.4f} mm/h")

# P3.2
print("\n-- P3.2  P'(78) con h = 1 h")
P78_h1 = derivada_central(lluvia, 78, 1)
print(f"  P'(78) = ({lluvia[79]} - {lluvia[77]}) / (2*1) = {P78_h1:.4f} mm/h")
print(f"  h = 3 h: {intensidad[78]:.4f} mm/h  |  h = 1 h: {P78_h1:.4f} mm/h  |  "
      f"diferencia: {intensidad[78] - P78_h1:.4f} mm/h")

# P3.3
print("\n-- P3.3  Mayor intensidad sobre la comuna de Talca")
AREA_M2 = 232 * 1_000_000          # 232 km² en m²
i_m = intensidad[t_max] / 1000     # mm/h -> m/h
volumen_hora = i_m * AREA_M2
print(f"  V = {i_m:.4f} m/h * {AREA_M2} m² = {volumen_hora:.4f} m³/h")

# P3.4
print("\n-- P3.4  Variación del caudal, fórmula central con h = 1 día")
caudal = leer_csv("caudal_maule.csv", "t_dias", "Q_m3s")
h = 1
dQ = {}
for t in range(1, 8):
    dQ[t] = derivada_central(caudal, t, h)
    print(f"  Q'({t}) = ({caudal[t + h]} - {caudal[t - h]}) / (2*{h}) "
          f"= {dQ[t]:.4f} (m³/s)/día")

sube = max(dQ, key=dQ.get)
baja = min(dQ, key=dQ.get)
print(f"\n  Sube más rápido: t = {sube} días ({dQ[sube]:.4f})")
print(f"  Baja más rápido: t = {baja} días ({dQ[baja]:.4f})")
for t in range(1, 7):
    if dQ[t] * dQ[t + 1] < 0:
        print(f"  Q' cambia de signo entre t = {t} y t = {t + 1} días")

# resultados
RESULTS.mkdir(exist_ok=True)
(RESULTS / "p3_resultados.md").write_text(
    "# Pregunta 3\n\n## Intensidad de la lluvia (h = 3 h)\n\n"
    "| t [h] | " + " | ".join(str(t) for t in intensidad) + " |\n"
    "|" + "---|" * (len(intensidad) + 1) + "\n"
    "| P'(t) [mm/h] | " + " | ".join(f"{v:.4f}" for v in intensidad.values()) + " |\n\n"
    f"P'(78) con h = 1 h: {P78_h1:.4f} mm/h\n\n"
    f"Volumen por hora sobre Talca: {volumen_hora:.4f} m³/h\n\n"
    "## Variación del caudal (h = 1 día)\n\n"
    "| t [días] | " + " | ".join(str(t) for t in dQ) + " |\n"
    "|" + "---|" * (len(dQ) + 1) + "\n"
    "| Q'(t) [(m³/s)/día] | " + " | ".join(f"{v:.4f}" for v in dQ.values()) + " |\n",
    encoding="utf-8")
print("\n  -> results/p3_resultados.md")
