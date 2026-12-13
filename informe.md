# Informe — Laboratorio 4: Sistema frontal de junio 2023 en el Maule

**Nombre:** Belén Parra Fierro  **RUT:**  21.733.307-5 **Sección:** 2

**Nombre:** Cristóbal Pereira Sáez  **RUT:**  21.636.321-3 **Sección:** 2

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

Órdenes superiores (un ejemplo de cada uno; el resto se calcula igual):

- Orden 2: f[39, 42, 45] = (0,4333 − 0,9000) / (45 − 39) = −0,0778
- Orden 3: f[39, …, 51] = (0,1778 − (−0,0778)) / (51 − 39) = 0,0213
- Orden 4: f[39, …, 54] = (−0,0145 − 0,0213) / (54 − 39) = −0,0024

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

### P2.4 Peak con grado 2, S = {1, 2, 3}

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

### P3.1 Intensidad de la lluvia (h = 3 h)

Fórmula central de 3 puntos: P′(t) ≈ [P(t + h) − P(t − h)] / (2h)

| t [h] | Reemplazo | P′(t) [mm/h] |
| --- | --- | --- |
| 6 | (23,6 − 1,4) / 6 | 3,7000 |
| 18 | (53,0 − 36,7) / 6 | 2,7167 |
| 30 | (70,7 − 55,8) / 6 | 2,4833 |
| 54 | (102,2 − 90,6) / 6 | 1,9333 |
| 78 | (149,7 − 122,7) / 6 | 4,5000 |

La mayor intensidad de la tabla es **4,5000 mm/h en t = 78 h** (25 de junio, 06:00).

**Interpretación:** Interpretación: en torno a las 78 h (25 de junio, 06:00) la lluvia acumulada creció en promedio 4,5 mm por cada hora, la mayor intensidad entre los cinco instantes calculados. Es un promedio entre las 75 y las 81 h, no la intensidad exacta de ese momento.

### P3.2 P′(78) con h = 1 h

P′(78) ≈ [P(79) − P(77)] / 2 = (148,7 − 141,5) / 2 = **3,6000 mm/h**

Con h = 3 h se obtuvo 4,5000 mm/h (diferencia: 0,9000 mm/h).

**Interpretación:** h = 1 h representa mejor las 06:00, porque usa datos más cercanos y el error de la fórmula central es de orden h². Con h = 3 h se mezcla un tramo muy lluvioso (25,5 mm entre 75 y 78 h) con uno casi seco (1,5 mm entre 78 y 81 h). Como la lluvia cambia tan bruscamente, 3,6000 mm/h sigue siendo una aproximación.

### P3.3 Agua por hora sobre Talca

4,5000 mm/h = 0,0045 m/h; área = 232 km² = 232000000 m²

V = 0,0045 m/h · 232000000 m² = **1044000,0000 m³/h**

**Interpretación:** sobre la comuna caían cerca de 1 millón de m³ de agua por hora, es decir, unas 418 piscinas olímpicas (≈ 290 m³/s), más que el caudal del Maule antes del temporal (268,15 m³/s). Supone que llovió igual en toda la comuna.

### P3.4 Variación del caudal (h = 1 día)

Q′(t) ≈ [Q(t + 1) − Q(t − 1)] / 2

| t [días] | Reemplazo | Q′(t) [(m³/s)/día] |
| --- | --- | --- |
| 1 | (5481,77 − 1072,99) / 2 | 2204,3900 |
| 2 | (5210,95 − 3442,50) / 2 | 884,2250 |
| 3 | (3530,83 − 5481,77) / 2 | −975,4700 |
| 4 | (2414,46 − 5210,95) / 2 | −1398,2450 |
| 5 | (1980,53 − 3530,83) / 2 | −775,1500 |
| 6 | (1658,59 − 2414,46) / 2 | −377,9350 |
| 7 | (1457,81 − 1980,53) / 2 | −261,3600 |

- Subió más rápido: t = 1 (23 de junio), 2204,3900 (m³/s)/día.
- Bajó más rápido: t = 4 (26 de junio), −1398,2450 (m³/s)/día.
- Q′ cambia de signo entre t = 2 y t = 3 (24 y 25 de junio).

**Interpretación:** Q′ positivo indica que el río subía y negativo que bajaba, así que el máximo está entre t = 2 y t = 3 días (24 y 25 de junio). Esto concuerda con la Pregunta 2, donde t* = 2,4419 días.

---

## Pregunta 4 — Integración de Newton-Cotes

Intervalo t ∈ [0, 12] días, h = 1 día = 86400 s. Cada bloque multiplica h por su suma ponderada.

### P4.1 Trapecio (12 tramos)

Por bloque: V = (h/2)(Q₀ + Q₁)

| Bloque [días] | Suma ponderada [m³/s] | V [Mm³] |
| --- | --- | --- |
| [0, 1] | 1072,99 + 3442,50 | 195,0692 |
| [1, 2] | 3442,50 + 5481,77 | 385,5285 |
| [2, 3] | 5481,77 + 5210,95 | 461,9255 |
| [3, 4] | 5210,95 + 3530,83 | 377,6449 |
| [4, 5] | 3530,83 + 2414,46 | 256,8365 |
| [5, 6] | 2414,46 + 1980,53 | 189,8636 |
| [6, 7] | 1980,53 + 1658,59 | 157,2100 |
| [7, 8] | 1658,59 + 1457,81 | 134,6285 |
| [8, 9] | 1457,81 + 1329,45 | 120,4096 |
| [9, 10] | 1329,45 + 1376,21 | 116,8845 |
| [10, 11] | 1376,21 + 1533,62 | 125,7047 |
| [11, 12] | 1533,62 + 1488,36 | 130,5495 |

**V = 2652,2549 Mm³**

**Interpretación:** por el río pasaron cerca de 2652 Mm³ en 12 días, un caudal medio de unos 2558 m³/s, casi 10 veces el caudal previo al temporal.

### P4.2 Simpson (6 bloques)

Por bloque: V = (h/3)(Q₀ + 4Q₁ + Q₂)

| Bloque [días] | Suma ponderada [m³/s] | V [Mm³] |
| --- | --- | --- |
| [0, 2] | 1072,99 + 4 · 3442,50 + 5481,77 | 585,3531 |
| [2, 4] | 5481,77 + 4 · 5210,95 + 3530,83 | 859,8643 |
| [4, 6] | 3530,83 + 4 · 2414,46 + 1980,53 | 436,8730 |
| [6, 8] | 1980,53 + 4 · 1658,59 + 1457,81 | 290,0938 |
| [8, 10] | 1457,81 + 4 · 1329,45 + 1376,21 | 234,7724 |
| [10, 12] | 1376,21 + 4 · 1533,62 + 1488,36 | 259,1726 |

**V = 2666,1292 Mm³**

**Interpretación:**Simpson da 13,8743 Mm³ más que el trapecio (≈ 0,5 %). La diferencia es pequeña y viene de que Simpson ajusta parábolas, que siguen mejor la curvatura de la crecida que las rectas.

### P4.3 Simpson 3/8 (4 bloques)

Por bloque: V = (3h/8)(Q₀ + 3Q₁ + 3Q₂ + Q₃)

| Bloque [días] | Suma ponderada [m³/s] | V [Mm³] |
| --- | --- | --- |
| [0, 3] | 1072,99 + 3 · 3442,50 + 3 · 5481,77 + 5210,95 | 1071,0387 |
| [3, 6] | 5210,95 + 3 · 3530,83 + 3 · 2414,46 + 1980,53 | 810,8861 |
| [6, 9] | 1980,53 + 3 · 1658,59 + 3 · 1457,81 + 1329,45 | 410,1574 |
| [9, 12] | 1329,45 + 3 · 1376,21 + 3 · 1533,62 + 1488,36 | 374,1325 |

**V = 2666,2148 Mm³**

**Interpretación:** difiere de Simpson en solo 0,0857 Mm³. Las dos reglas tienen error del mismo orden, por lo que es esperable que casi coincidan.

### P4.4 Newton-Cotes n = 4 (3 bloques)

Por bloque: V = (2h/45)(7Q₀ + 32Q₁ + 12Q₂ + 32Q₃ + 7Q₄)

| Bloque [días] | Suma ponderada [m³/s] | V [Mm³] |
| --- | --- | --- |
| [0, 4] | 7 · 1072,99 + 32 · 3442,50 + 12 · 5481,77 + 32 · 5210,95 + 7 · 3530,83 | 1439,6866 |
| [4, 8] | 7 · 3530,83 + 32 · 2414,46 + 12 · 1980,53 + 32 · 1658,59 + 7 · 1457,81 | 725,8538 |
| [8, 12] | 7 · 1457,81 + 32 · 1329,45 + 12 · 1376,21 + 32 · 1533,62 + 7 · 1488,36 | 494,4228 |

**V = 2659,9633 Mm³**

**Interpretación:** queda entre el trapecio y los dos Simpson (6,1659 Mm³ menos que Simpson). Aunque es la de mayor orden, no hay evidencia de que sea la más exacta, porque los datos no describen una curva suave.

### P4.5 Exceso respecto del caudal sin temporal

V_base = 268,15 m³/s · 12 · 86400 s = 278,0179 Mm³

Exceso = 2666,1292 − 278,0179 = **2388,1113 Mm³**

Respecto de Colbún: 2388,1113 / 1544 · 100 = **154,6704 %**

**Interpretación:** el exceso equivale a más de un embalse Colbún y medio. Ese volumen no se podría haber almacenado completo en él, ni siquiera partiendo vacío, lo que muestra la magnitud de la crecida.

---

## Pregunta 5 — Volúmenes llovidos y análisis crítico

### P5.1 Volumen total sobre Talca

V = P(96) · A = 0,1558 m · 232000000 m² = **36145600,0000 m³**

Piscinas olímpicas: 36145600,0000 / 2500 = **14458,2400**

**Interpretación:** sobre Talca cayeron unos 36,1 millones de m³, cerca del 1,5 % del exceso que llevó el Maule. Es esperable, porque el río recoge agua de una cuenca mucho mayor que la comuna.

### P5.2 Lluvia del 23 y del 24 de junio

23 jun = P(48) − P(24) y 24 jun = P(72) − P(48), con P(24) = 54,6 mm y P(72) = 114,8 mm.

| P(48) [mm] | 23 jun [mm] | 24 jun [mm] |
| --- | --- | --- |
| Estimado: 82,9100 | 82,9100 − 54,6 = 28,3100 | 114,8 − 82,9100 = 31,8900 |
| Real: 82,4000 | 82,4000 − 54,6 = 27,8000 | 114,8 − 82,4000 = 32,4000 |
| Cambio | −0,5100 | +0,5100 |

**Interpretación:** al usar el dato real, el 23 de junio baja 0,5100 mm y el 24 sube lo mismo, porque P(48) separa ambos días. El total de los dos días (60,2 mm) no cambia.

### P5.3 P(96) − P(0) como integral

sumar la intensidad en el tiempo devuelve la lluvia acumulada. En la Pregunta 3 se hizo el camino de derivar (de acumulado a tasa) y en la Pregunta 4 el de integrar (de tasa, el caudal, a volumen).

### P5.4 Volumen más confiable

El más confiable es Simpson (2666,1292 Mm³): su error es de orden h⁴, mejor que el h² del trapecio, y casi coincide con Simpson 3/8. Newton-Cotes n = 4 tiene orden h⁶, pero esa ventaja exige una función suave, y la crecida cambia bruscamente. Además, los datos son promedios diarios, así que las cuatro reglas son aproximaciones y difieren en menos de 0,6 %.

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual)                                                                       | Qué usó de la respuesta                         | Cómo lo verificó                                                              |
| --- | ----------------- | -------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------- |
| 1   | Datos (Tabla 1)   | Claude (Anthropic)   | "puedes ordenar estos datos en un csv, por favor" (con la Tabla 1 pegada)              | CSV de lluvia                                     | Comparamos los datos entregados por el profesor con los que nos entrego la IA. |
| 2   | Datos (Tabla 2)   | Claude (Anthropic)   | "puedes ordenar estos datos en un csv tambien, por favor" (con la Tabla 2 pegada)      | CSV de caudal                                     | Comparamos los datos entregados por el profesor con los que nos entrego la IA. |
| 3   | P1 y P2           | Claude (Anthropic)   | "Se puede aprovechar interpolation.py para hacer p1 y p2, no? como podemos adaptarlo?" | Scripts p1_newton.py y p2_vandermonde_lagrange.py | Comparar los resultados                                                        |
| 4 | P3.2 | Claude (Anthropic) | "me dio el siguiente error, por si acaso, estos son los csv que utilicé [se adjuntó el error KeyError: 79]" | Filas t = 77 y t = 79 del CSV | Se encontraron y agregaron datos faltantes al CSV de lluvia, comprobados luego con los datos de la guia |
| 5 | P4, P5 | Claude (Anthropic) | "Por que p4 y p5 no generan los resultados que deberían?" | Código que guarda en results/ | Se arreglaron unos errores de typeo en los print de P4 y P5 |
| 6 | Repositorio | Claude (Anthropic) | "como deshago un git add? añadí uno de los archivos de prueba por error en vez del final" | Comando git restore --staged | Comando utilizado para deshacer un git add erroneo |

**Límites o errores de la IA detectados:**
- Errores minimos con valores equivocados al utilizar ciertas formulas.
- Valores faltantes luego de ordenar los datos en el CSV "lluvia_talca.csv"
