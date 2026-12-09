# Evaluación Cálculo Numérico — Sistema frontal de junio 2023 en el Maule

Integrantes: Belén Parra Fierro,  Cristóbal Pereira Saez • Sección: 2

---

* Una sección por pregunta y un apartado por inciso, en el mismo orden de esta evaluación.
* En cada inciso: fórmula utilizada, reemplazo de valores, resultado con unidades y una
  interpretación de una o dos líneas.
* Las tablas pedidas (diferencias divididas, P′(t), Q′(t), volúmenes) como tablas Markdown.

### Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton) · 14 puntos

El sensor de Talca no registró la lluvia acumulada a las 00:00 del 24 de junio (t = 48). Usted debe
reconstruirla con un polinomio de Newton de grado 4.

1. Con los 5 nodos S = {39, 42, 45, 51, 54} de la Tabla 1, construya la tabla de diferencias divididas
   hasta orden 4. Observe que los nodos no son equiespaciados.
2. Decida si t = 48 está más cerca de x₀ o de x , escriba N(t) con la fórmula de Newton que
   corresponda y estime P(48). ¿Cambiaría el resultado si usara la otra fórmula? Justifique.
3. Agregue el nodo t = 57 y use el término f[x₀, …, x₅](t − x₀)⋯(t − x₄) para estimar el error cometido
   en P(48).
4. Más tarde se recuperó el dato desde un respaldo: P(48) = 82,4 mm. Calcule el error absoluto y
   relativo de su estimación del inciso 2 y compárelo en magnitud y en signo con el error estimado
   en el inciso 3. ¿Qué hipótesis de la fórmula del error no se cumple del todo con datos de lluvia?



### Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange) ·

12 puntos
La Tabla 2 solo trae promedios diarios, pero SENAPRED necesita saber en qué momento el Maule alcanzó
su máximo. Use los 4 nodos S = {0, 1, 2, 3} (22 al 25 de junio).

1. Plantee el sistema AX = B de 4 × 4 con la matriz de Vandermonde para P₃(t) = a₃t³ + a₂t² + a₁t + a₀
   y resuélvalo.
2. Escriba el mismo polinomio en la forma de Lagrange y verifique que ambas formas entregan el
   mismo valor en t = 2,5.
3. Derive P₃(t), resuelva P₃′(t) = 0 y elija la raíz que tiene sentido físico. Obtenga el instante t* del
   peak, el caudal máximo P₃(t*) y exprese t* como fecha y hora aproximada.
4. Repita el inciso 3 con el polinomio de grado 2 por S = {1, 2, 3}. Compare ambos peaks y diga si
   cada cálculo es interpolación o extrapolación.


### Pregunta 3 — Tasas de variación (Diferenciación numérica)

La intensidad de la lluvia es la tasa de variación de la lluvia acumulada: i(t) = P′(t), en mm/h. Del mismo
modo, Q′(t) mide qué tan rápido sube o baja el río, en (m³/s) por día.

1. Complete la tabla con la fórmula de 3 puntos central y h = 3 h. Indique en qué momento la lluvia
   fue más intensa.

| t [h]          | 6 | 18 | 30 | 54 | 78 |
| -------------- | - | -- | -- | -- | -- |
| P′(t) [mm/h]  |   |    |    |    |    |

2. Con el dato adicional de la Tabla 1, calcule P′(78) con h = 1 h y compárelo con el valor de h = 3 h.
   ¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?

3. Convierta la mayor intensidad del inciso 1 en metros cúbicos de agua por hora que caían sobre
   toda la comuna de Talca.
4. Complete la tabla de Q′(t) del río Maule con la fórmula central (h = 1 día). Indique qué día el río
   subió más rápido, qué día bajó más rápido y entre qué días Q′ cambia de signo. Relacione esto
   con el peak de la Pregunta 2.

| t [días]             | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --------------------- | - | - | - | - | - | - | - |
| Q′(t) [(m³/s)/día] |   |   |   |   |   |   |   |



### Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de NewtonCotes por tramos)

El volumen de agua que pasó por el río desde el 22 de junio hasta el 4 de julio es la integral del caudal en esos 12 días (13 nodos):

V = ∫ Q(t) dt entre t = 0 y t = 12,   con h = 1 día = 86.400 s

1. Aproxime V con la regla del Trapecio aplicada en los 12 tramos y sumada.
2. Aproxime V con la regla de Simpson aplicada en 6 bloques de 2 tramos ([0,2], [2,4], …, [10,12]).
3. Aproxime V con la regla de Simpson 3/8 aplicada en 4 bloques de 3 tramos ([0,3], [3,6], [6,9],
   [9,12]).
4. Aproxime V con la fórmula cerrada de Newton-Cotes de n = 4 aplicada en 3 bloques de 4 tramos
   ([0,4], [4,8], [8,12]).
5. A su resultado del inciso 2 réstele el volumen que el río habría llevado igual sin temporal (268,15
   m³/s durante 12 días). Compare ese exceso con la capacidad del embalse Colbún, 1.544 millones
   de m³, y expréselo como porcentaje.



### Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

1. Calcule el volumen total de agua que cayó sobre la comuna de Talca en los 4 días (use P(96) y la
   superficie de 232 km²). Exprese el resultado en m³ y en piscinas olímpicas de 2.500 m³.
2. Usando su P(48) estimado en la Pregunta 1, calcule cuántos mm llovieron el 23 y el 24 de junio.
   Luego repítalo con el valor real (82,4 mm) y diga cuánto cambia cada día.
3. Explique por qué P(96) − P(0) es la integral de la intensidad i(t) entre 0 y 96 h, y qué relación
   tiene esto con la Pregunta 3 y la Pregunta 4.
4. En no más de 6 líneas: ¿cuál de los volúmenes de la Pregunta 4 le parece más confiable y por
   qué? Considere el orden del error de cada fórmula y que la Tabla 2 contiene promedios diarios y
   no mediciones instantáneas.

### Promts utilizados
