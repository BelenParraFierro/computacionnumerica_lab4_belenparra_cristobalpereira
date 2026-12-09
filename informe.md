# Informe — Laboratorio 4: Sistema frontal de junio 2023 en el Maule

**Nombre:** Belén Parra Fierro  **RUT:**  21.733.307-5 **Sección:** 2

**Nombre:** Cristóbal Pereira Saez  **RUT:**  **Sección:** 2

Todos los resultados se obtienen con los scripts de `src/` y se muestran con 4 decimales.

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### P1.1 Tabla de diferencias divididas

Nodos S = {39, 42, 45, 51, 54} h (no equiespaciados: el salto 45 → 51 es de 6 h, el resto de 3 h).

Fórmula:

f[x_k, …, x_{k+i}] = (f[x_{k+1}, …, x_{k+i}] − f[x_k, …, x_{k+i−1}]) / (x_{k+i} − x_k)

Reemplazo (orden 1):

- f[39, 42] = (77,1 − 74,4) / (42 − 39) = 0,9000 mm/h
- f[42, 45] = (78,4 − 77,1) / (45 − 42) = 0,4333 mm/h
- f[45, 51] = (90,6 − 78,4) / (51 − 45) = 2,0333 mm/h
- f[51, 54] = (96,8 − 90,6) / (54 − 51) = 2,0667 mm/h

| k | t_k [h] | P(t_k) [mm] | Orden 1 | Orden 2  | Orden 3  | Orden 4  |
| - | ------- | ----------- | ------- | -------- | -------- | -------- |
| 0 | 39      | 74,4000     | 0,9000  | −0,0778 | 0,0213   | −0,0024 |
| 1 | 42      | 77,1000     | 0,4333  | 0,1778   | −0,0145 |          |
| 2 | 45      | 78,4000     | 2,0333  | 0,0037   |          |          |
| 3 | 51      | 90,6000     | 2,0667  |          |          |          |
| 4 | 54      | 96,8000     |         |          |          |          |

**Interpretación:** las diferencias de orden 1 son la intensidad media en cada tramo [mm/h]. Entre 45 y 51 h se pasa de 0,43 a 2,03 mm/h: la lluvia se intensificó justo en el intervalo donde falta el dato.

### P1.2 Elección de fórmula y estimación de P(48)

|48 − x₀| = |48 − 39| = 9 h y |48 − x₄| = |48 − 54| = 6 h. El punto está más cerca de x₄, así que se usa la **fórmula regresiva** (diagonal inferior de la tabla):

N(t) = f[x₄] + f[x₃,x₄](t − x₄) + f[x₂,x₃,x₄](t − x₄)(t − x₃) + f[x₁,…,x₄](t − x₄)(t − x₃)(t − x₂) + f[x₀,…,x₄](t − x₄)(t − x₃)(t − x₂)(t − x₁)

N(t) = 96,8000 + 2,0667(t − 54) + 0,003704(t − 54)(t − 51) − 0,014506(t − 54)(t − 51)(t − 45) − 0,002387(t − 54)(t − 51)(t − 45)(t − 42)

Reemplazo en t = 48:

| Término | Cálculo                       | Valor [mm] |
| -------- | ------------------------------ | ---------- |
| 0        | 96,8000                        | 96,8000    |
| 1        | 2,0667 · (−6)                | −12,4000  |
| 2        | 0,003704 · (−6)(−3)         | 0,0667     |
| 3        | −0,014506 · (−6)(−3)(3)    | −0,7833   |
| 4        | −0,002387 · (−6)(−3)(3)(6) | −0,7733   |

**P(48) ≈ 82,9100 mm**

Con la fórmula progresiva se obtiene el mismo valor, 82,9100 mm. **No cambia**, porque por 5 nodos distintos pasa un único polinomio de grado ≤ 4: las dos fórmulas son el mismo polinomio escrito de otra forma. La regresiva solo conviene porque sus primeros términos usan los nodos más cercanos a t = 48, y así con menos términos ya se llega cerca del valor final.

### P1.3 Error estimado agregando t = 57

Con P(57) = 102,2 mm se extiende la tabla y se obtiene f[x₀, …, x₅] = 0,00017147.

E(48) ≈ f[x₀, …, x₅](48 − 39)(48 − 42)(48 − 45)(48 − 51)(48 − 54)
E(48) ≈ 0,00017147 · (9)(6)(3)(−3)(−6) = 0,00017147 · 2916 = **0,5000 mm**

**Interpretación:** el término de corrección indica que el polinomio de grado 4 subestimaría P(48) en unos 0,5 mm (≈ 0,6 % del valor).

### P1.4 Comparación con el valor real P(48) = 82,4 mm

- Error real = P_real − P_estimado = 82,4 − 82,9100 = **−0,5100 mm**
- Error absoluto = |−0,5100| = **0,5100 mm**
- Error relativo = 0,5100 / 82,4 = **0,0062 (0,62 %)**

|                 | Error [mm] | Signo |
| --------------- | ---------- | ----- |
| Estimado (P1.3) | +0,5000    | +     |
| Real (P1.4)     | −0,5100   | −    |

**Análisis:** la fórmula acertó el **orden de magnitud** (0,50 frente a 0,51 mm), pero **no el signo**: predijo que el polinomio subestimaba y en realidad sobreestimó. La fórmula del error supone que f es n + 1 veces derivable y que f⁽⁵⁾ casi no cambia en el intervalo, de modo que f[x₀, …, x₅] represente bien a f⁽⁵⁾(c)/5!. La lluvia acumulada no cumple bien esa suavidad: llega en pulsos (la intensidad salta de 0,43 a 2,03 mm/h entre 42–45 y 45–51 h). Además, los datos vienen de un modelo (ERA5) redondeados a 0,1 mm, y ese ruido se amplifica en las diferencias de orden alto.

---

## Pregunta 2 — Peak de la crecida (Vandermonde y Lagrange)

### P2.1 Sistema de Vandermonde 4 × 4

Nodos S = {0, 1, 2, 3} días, P₃(t) = a₃t³ + a₂t² + a₁t + a₀. Se exige P₃(t_i) = Q(t_i):

| t³ | t² | t | 1 | Q [m³/s] |
| --- | --- | - | - | --------- |
| 0   | 0   | 0 | 1 | 1072,99   |
| 1   | 1   | 1 | 1 | 3442,50   |
| 8   | 4   | 2 | 1 | 5481,77   |
| 27  | 9   | 3 | 1 | 5210,95   |

Se resuelve por eliminación gaussiana con pivoteo parcial:

a₃ = −329,9750 · a₂ = 824,8050 · a₁ = 1874,6800 · a₀ = 1072,9900

**P₃(t) = −329,9750t³ + 824,8050t² + 1874,6800t + 1072,9900 [m³/s]**

Verificación: P₃ reproduce los 4 caudales de la tabla, y `numpy.linalg.solve` entrega los mismos coeficientes.

### P2.2 Forma de Lagrange y verificación en t = 2,5

P₃(t) = Σ Q(t_k) · l_k(t), con

- l₀(t) = (t − 1)(t − 2)(t − 3) / (−6)  →  l₀(2,5) = 0,0625
- l₁(t) = t(t − 2)(t − 3) / 2  →  l₁(2,5) = −0,3125
- l₂(t) = t(t − 1)(t − 3) / (−2)  →  l₂(2,5) = 0,9375
- l₃(t) = t(t − 1)(t − 2) / 6  →  l₃(2,5) = 0,3125

(Control: 0,0625 − 0,3125 + 0,9375 + 0,3125 = 1.)

P₃(2,5) = 1072,99(0,0625) + 3442,50(−0,3125) + 5481,77(0,9375) + 5210,95(0,3125)
= 67,0619 − 1075,7813 + 5139,1594 + 1628,4219 = **5758,8619 m³/s**

Con Vandermonde se obtiene P₃(2,5) = 5758,8619 m³/s. Los dos valores coinciden, como debe ser, porque es el mismo polinomio único.

### P2.3 Peak con P₃

P₃′(t) = −989,9250t² + 1649,6100t + 1874,6800 = 0

t = [−1649,6100 ± √(1649,6100² − 4(−989,9250)(1874,6800))] / (2 · (−989,9250))
= [−1649,6100 ± 3185,0249] / (−1979,8500)

- t = −0,7755: se descarta, porque está fuera de [0, 3] (antes del temporal) y P₃″ > 0 (es un mínimo).
- **t\* = 2,4419 días**: está dentro de [0, 3] y P₃″(t\*) = −1979,85(2,4419) + 1649,61 = −3185,0249 < 0, así que es un **máximo**.

**Q_max = P₃(2,4419) = 5764,2986 m³/s**

Fecha: 2,4419 días después del 22 jun 00:00 → 24 jun + 0,4419 · 24 h = 10,61 h → **24 de junio de 2023, ≈ 10:36 GMT** (≈ 06:36 hora de Chile, UTC−4).

### P2.4 Peak con grado 2, S =

Sistema 3 × 3 de Vandermonde: P₂(t) = −1155,0450t² + 5504,4050t − 906,8600 [m³/s]

P₂′(t) = −2310,0900t + 5504,4050 = 0 → **t\* = 2,3828 días** (P₂″ = −2310,09 < 0, máximo)

**Q_max = P₂(2,3828) = 5650,9958 m³/s** → **24 de junio, ≈ 09:11 GMT** (≈ 05:11 hora de Chile)

|                    | Grado 3      | Grado 2      |
| ------------------ | ------------ | ------------ |
| t\* [días]        | 2,4419       | 2,3828       |
| Fecha y hora (GMT) | 24 jun 10:36 | 24 jun 09:11 |
| Q_max [m³/s]      | 5764,2986    | 5650,9958    |

Los dos peaks difieren en ≈ 1,4 h y 113,30 m³/s (≈ 2 %). Ambos son **interpolación**: t\* = 2,4419 ∈ [0, 3] y t\* = 2,3828 ∈ [1, 3]. Los dos modelos coinciden en que el peak fue la mañana del 24 de junio. El valor exacto depende del modelo, y hay que tener en cuenta que la Tabla 2 son promedios diarios asignados a las 00:00 de cada día, no mediciones instantáneas.

---

## Pregunta 3 — Diferenciación numérica

_(pendiente)_

## Pregunta 4 — Integración de Newton-Cotes

_(pendiente)_

## Pregunta 5 — Volúmenes llovidos y análisis crítico

_(pendiente)_

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual)                                                                       | Qué usó de la respuesta                         | Cómo lo verificó                                                              |
| --- | ----------------- | -------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------- |
| 1   | Datos (Tabla 1)   | Claude (Anthropic)   | "puedes ordenar estos datos en un csv, por favor" (con la Tabla 1 pegada)              | CSV de lluvia                                     | Comparamos los datos entregados por el profesor con los que nos entrego la IA. |
| 2   | Datos (Tabla 2)   | Claude (Anthropic)   | "puedes ordenar estos datos en un csv tambien, por favor" (con la Tabla 2 pegada)      | CSV de caudal                                     | Comparamos los datos entregados por el profesor con los que nos entrego la IA. |
| 3   | P1 y P2           | Claude (Anthropic)   | "Se puede aprovechar interpolation.py para hacer p1 y p2, no' como podemos adaptarlo?" | Scripts p1_newton.py y p2_vandermonde_lagrange.py | Comparar los resultados                                                        |

**Límites o errores de la IA detectados:**
