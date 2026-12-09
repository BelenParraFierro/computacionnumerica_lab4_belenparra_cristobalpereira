# README — Laboratorio 4: Sistema frontal de junio 2023 en el Maule

**Nombre:** Belén Parra Fierro  **RUT:**  21.733.307-5 **Sección:** 2

**Nombre:** Cristóbal Pereira Saez  **RUT:**  **Sección:** 2

---

### Descripción

Laboratorio 4 de Cálculo Numérico. Se aplican interpolación (Tema 4) y diferenciación
e integración numérica (Tema 5) a datos reales del sistema frontal que afectó al Maule
entre el 22 y el 26 de junio de 2023.

**Datos** (`data/`):

- `lluvia_talca.csv`: lluvia acumulada en Talca P(t) [mm], cada 3 h, del 22 al 26 de junio
  (t [h] desde las 00:00 del 22 jun). Falta el dato en t = 48 h. Fuente: ERA5 (Open-Meteo).
- `caudal_maule.csv`: caudal medio diario del río Maule cerca de Constitución Q(t) [m³/s],
  del 15 de junio al 15 de julio (t [días] desde el 22 jun). Fuente: GloFAS (Open-Meteo).

**Preguntas:**

- P1: reconstruir P(48) con interpolación de Newton (diferencias divididas).
- P2: estimar el momento y el valor del peak de la crecida con Vandermonde y Lagrange.
- P3: intensidad de la lluvia y variación del caudal con derivación numérica de 3 puntos.
- P4: volumen evacuado por el Maule con Newton-Cotes por tramos.
- P5: volumen llovido sobre Talca y análisis crítico.

### Estructura del repositorio.

```
computacionnumerica_lab4_belenparra_cristobalpereira/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/
└── (tablas y gráficos generados)
```

### Requisitos

- Python 3.13.7
- Dependencias con versión fija:

```bash
pip install -r requirements.txt
```

### Ejecución

```bash
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
```

### Herramientas de IA utilizadas

* Claude (Anthropic)
