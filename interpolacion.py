"""
Interpolación Polinomial (Lagrange, Newton, Hermite)
Solo usa la biblioteca estándar de Python (math y fractions).
Ejecutar:  python interpolacion.py
"""
import math
from fractions import Fraction


# Herramientas de polinomios: un polinomio es una lista de coeficientes
# [c0, c1, c2, ...]  ->  c0 + c1*x + c2*x^2 + ...
# Funciona con float y con Fraction (para resultados exactos).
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


def p_texto(p, decimales=6):
    """Polinomio como texto, de mayor a menor grado."""
    terminos = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c == 0:
            continue
        if isinstance(c, Fraction):
            txt = str(abs(c)) if c.denominator == 1 else f"({abs(c)})"
        else:
            txt = f"{abs(c):.{decimales}f}"
        if i == 0:
            t = txt
        elif i == 1:
            t = f"{txt}x"
        else:
            t = f"{txt}x^{i}"
        signo = "-" if c < 0 else "+"
        terminos.append((signo, t))
    if not terminos:
        return "0"
    s = ("-" if terminos[0][0] == "-" else "") + terminos[0][1]
    for signo, t in terminos[1:]:
        s += f" {signo} {t}"
    return s


# Métodos de interpolación

def base_lagrange(xs, k):
    """Polinomio base l_k(x) = prod_{i != k} (x - x_i)/(x_k - x_i)."""
    l = [1]
    for i, xi in enumerate(xs):
        if i != k:
            denom = xs[k] - xi
            l = p_mult(l, [-xi / denom, 1 / denom])
    return l


def lagrange(xs, ys):
    """Devuelve el polinomio interpolante P(x) = sum f(x_k) l_k(x)."""
    P = [0]
    for k in range(len(xs)):
        P = p_sumar(P, p_escalar(base_lagrange(xs, k), ys[k]))
    return P


def tabla_diferencias(xs, ys):
    """Tabla triangular: tabla[j][k] = f[x_k, ..., x_{k+j}]."""
    n = len(xs)
    tabla = [list(ys)]
    for j in range(1, n):
        anterior = tabla[-1]
        col = [(anterior[k + 1] - anterior[k]) / (xs[k + j] - xs[k])
               for k in range(n - j)]
        tabla.append(col)
    return tabla


def newton_progresivo(xs, tabla, x, grado=None):
    """N(x) con la diagonal superior (parte desde x0)."""
    n = len(xs) - 1 if grado is None else grado
    r, prod = 0.0, 1.0
    for j in range(n + 1):
        r += tabla[j][0] * prod
        prod *= (x - xs[j])
    return r


def newton_regresivo(xs, tabla, x, grado=None):
    """N(x) con la diagonal inferior (parte desde xn, hacia atrás)."""
    m = len(xs) - 1
    n = m if grado is None else grado
    r, prod = 0.0, 1.0
    for j in range(n + 1):
        r += tabla[j][m - j] * prod   # f[x_{m-j}, ..., x_m]
        prod *= (x - xs[m - j])
    return r


def imprimir_tabla(xs, tabla, dec=6):
    n = len(xs)
    encabezado = f"{'k':>2} {'x_k':>6} " + " ".join(
        f"{('f[ ]' if j == 0 else f'd.d.{j}'):>12}" for j in range(n))
    print(encabezado)
    for k in range(n):
        fila = f"{k:>2} {xs[k]:>6.2f} "
        for j in range(n - k):
            fila += f"{tabla[j][k]:>12.{dec}f} "
        print(fila)


def hermite(xs, fs, dfs):
    """H(x) = sum [a_k + b_k (x - x_k)] l_k(x)^2,
    a_k = f(x_k), b_k = f'(x_k) - 2 f(x_k) l_k'(x_k)."""
    H = [0]
    for k, xk in enumerate(xs):
        lk = base_lagrange(xs, k)
        dlk = p_evaluar(p_derivar(lk), xk)
        ak = fs[k]
        bk = dfs[k] - 2 * fs[k] * dlk
        termino = p_mult([ak - bk * xk, bk], p_mult(lk, lk))
        H = p_sumar(H, termino)
    while len(H) > 1 and H[-1] == 0:   # quitar ceros de grado alto
        H.pop()
    return H


def cota_error(K, xs, x):
    """E(x) <= K/(n+1)! * |x-x0|...|x-xn|."""
    prod = 1.0
    for xi in xs:
        prod *= abs(x - xi)
    return K / math.factorial(len(xs)) * prod


def titulo(t):
    print("\n" + "=" * 70)
    print(t)
    print("=" * 70)


# ---------------------------------------------------------------------------
# Ejercicios
# ---------------------------------------------------------------------------
def ejercicio_1():
    titulo("EJERCICIO 1 (Lagrange): f(x) = sen(pi x), S = {0, 1/6, 1/2}")
    f = lambda x: math.sin(math.pi * x)
    xs = [0, 1 / 6, 1 / 2]
    ys = [f(x) for x in xs]
    for k in range(3):
        print(f"  l{k}(x) = {p_texto(base_lagrange(xs, k))}")
    P = lagrange(xs, ys)
    print(f"\n  P(x) = {p_texto(P)}")
    x = 1 / 3
    aprox, real = p_evaluar(P, x), f(x)
    print(f"\n  P(1/3)        = {aprox:.6f}")
    print(f"  sen(pi/3) real = {real:.6f}")
    print(f"  Error real     = {abs(real - aprox):.6e}")
    # f'''(x) = -pi^3 cos(pi x)  ->  |f'''| <= pi^3 en [0, 1/2]
    K = math.pi ** 3
    print(f"  Cota de error  = {cota_error(K, xs, x):.6e}   (K = pi^3)")


def ejercicio_2():
    titulo("EJERCICIO 2 (Lagrange / error): sqrt(110) con S = {100, 121, 144}")
    xs = [100, 121, 144]
    ys = [10, 11, 12]
    x = 110
    print("  Valores de las bases en x = 110:")
    suma = 0
    for k in range(3):
        v = p_evaluar(base_lagrange(xs, k), x)
        suma += v
        print(f"    l{k}(110) = {v:.6f}")
    print(f"    Control: l0 + l1 + l2 = {suma:.6f}")
    P = lagrange(xs, ys)
    aprox, real = p_evaluar(P, x), math.sqrt(x)
    K = 3 / (8 * 100 ** 2.5)    # f'''(x) = 3/(8 x^(5/2)), máx en x = 100
    print(f"\n  P(110)          = {aprox:.6f}")
    print(f"  sqrt(110) real  = {real:.6f}")
    print(f"  Error real      = {abs(real - aprox):.6e}")
    print(f"  Cota de error   = {cota_error(K, xs, x):.6e}   (K = 3.75e-6)")
    print("  -> El error real queda bajo la cota.")


DATOS_X = [2.0, 2.2, 2.4, 2.6, 2.8]
DATOS_Y = [0.510376, 0.520784, 0.510415, 0.481331, 0.435916]


def ejercicio_3():
    titulo("EJERCICIO 3 (Newton): aproximar f(2.7) con 5 puntos")
    tabla = tabla_diferencias(DATOS_X, DATOS_Y)
    imprimir_tabla(DATOS_X, tabla)
    x = 2.7
    print(f"\n  {'Grado':>5} {'Progresiva':>14} {'Regresiva':>14}")
    for g in range(1, len(DATOS_X)):
        print(f"  {g:>5} {newton_progresivo(DATOS_X, tabla, x, g):>14.6f} "
              f"{newton_regresivo(DATOS_X, tabla, x, g):>14.6f}")
    print(f"\n  f(2.7) ~ {newton_regresivo(DATOS_X, tabla, x):.6f}  (grado 4)")
    print("""
  ¿Progresiva o regresiva? Conviene la REGRESIVA: 2.7 está al final de la
  tabla (entre 2.6 y 2.8), y la fórmula regresiva parte desde x = 2.8 usando
  primero los nodos más cercanos. Así, con pocos términos ya se obtiene una
  buena aproximación (ver tabla de grados). Con los 5 puntos ambas dan el
  mismo valor, porque el polinomio interpolante es único.""")
    return newton_regresivo(DATOS_X, tabla, x)


def ejercicio_4(valor_anterior):
    titulo("EJERCICIO 4 (Newton, ampliación): agregar (3.0, 0.421215)")
    xs = DATOS_X + [3.0]
    ys = DATOS_Y + [0.421215]
    tabla = tabla_diferencias(xs, ys)
    imprimir_tabla(xs, tabla)
    x = 2.7
    nuevo = newton_regresivo(xs, tabla, x)
    print(f"\n  Nueva diagonal (coef. agregados): f[x1..x5] = {tabla[4][1]:.6f}, "
          f"f[x0..x5] = {tabla[5][0]:.6f}")
    print(f"\n  f(2.7) con 5 puntos = {valor_anterior:.6f}")
    print(f"  f(2.7) con 6 puntos = {nuevo:.6f}")
    print(f"  Diferencia          = {abs(nuevo - valor_anterior):.6e}")
    print("""
  Cambió poco en valor absoluto (~1.2e-3, desde la 3a cifra decimal), pero
  la tabla muestra algo raro: la d.d. de orden 5 (~1.15) es mucho mayor que
  la de orden 4 (~0.008). Las d.d.1 venían bajando (-0.05, -0.15, -0.23) y
  el nuevo tramo da -0.07: el punto (3.0, 0.421215) rompe la tendencia de
  los datos, así que agregarlo no necesariamente mejora la estimación.
  Lo importante del método: solo se calculó UNA diagonal nueva y se sumó
  UN término, sin rehacer lo anterior.""")


def ejercicio_5():
    titulo("EJERCICIO 5 (Hermite): f(x) = 1/(1+x^2), S = {-4, -2, 0, 2, 4}")
    f = lambda x: Fraction(1) / (1 + x * x)
    df = lambda x: Fraction(-2 * x) / (1 + x * x) ** 2
    xs3 = [Fraction(v) for v in (-4, 0, 4)]
    xs5 = [Fraction(v) for v in (-4, -2, 0, 2, 4)]

    print("  Datos:")
    for x in xs5:
        print(f"    x = {str(x):>3}   f = {str(f(x)):>6}   f' = {str(df(x)):>8}")

    H3 = hermite(xs3, [f(x) for x in xs3], [df(x) for x in xs3])
    H5 = hermite(xs5, [f(x) for x in xs5], [df(x) for x in xs5])
    print(f"\n  H con 3 nodos (grado {len(H3) - 1}): H(x) = {p_texto(H3)}")
    print(f"\n  H con 5 nodos (grado {len(H5) - 1}):")
    print(f"  H(x) = {p_texto(H5)}")
    print("\n  En decimales:")
    print(f"  H(x) = {p_texto([float(c) for c in H5], 8)}")

    # Verificación de las condiciones de Hermite
    dH5 = p_derivar(H5)
    ok = all(p_evaluar(H5, x) == f(x) and p_evaluar(dH5, x) == df(x) for x in xs5)
    print(f"\n  Verificación H(xk) = f(xk) y H'(xk) = f'(xk): {'OK' if ok else 'FALLA'}")

    print(f"\n  {'x':>4} {'f(x)':>10} {'H 3 nodos':>11} {'H 5 nodos':>11} {'Error 5 nodos':>14}")
    for xv in (1, 2, 3, Fraction(7, 2)):
        x = Fraction(xv)
        fv, h3, h5 = float(f(x)), float(p_evaluar(H3, x)), float(p_evaluar(H5, x))
        print(f"  {float(x):>4} {fv:>10.6f} {h3:>11.6f} {h5:>11.6f} {abs(fv - h5):>14.6e}")
    print("""
  Con 5 nodos el polinomio pasa a ser de grado 8. En la zona central mejora
  (en x = 1 el error baja de 0.39 a 0.14, y x = 2 ahora es nodo), pero cerca
  de los extremos NO mejora: en x = 3 el error es igual y en x = 3.5 incluso
  empeora (0.045 -> 0.122). Es el fenómeno de Runge: subir el grado con nodos
  equiespaciados hace oscilar el polinomio en los bordes. Por eso en la
  práctica se usan nodos mejor distribuidos o interpolación por tramos.""")


def ejercicio_6():
    titulo("EJERCICIO 6 (Síntesis)")
    print("""
  (a) Tabla de 4 puntos a la que se agregan mediciones cada semana:
      NEWTON (diferencias divididas). Cada dato nuevo solo agrega una
      diagonal a la tabla y un término al polinomio; no se rehace nada.

  (b) Se conocen valor y velocidad (derivada) de un móvil en 3 instantes:
      HERMITE. Usa posición y velocidad en cada instante, y entrega un
      polinomio de grado 2n+1 = 5 que respeta ambas condiciones.

  (c) Demostrar en una prueba teórica que existe un polinomio de grado 2
      que pasa por 3 puntos dados: LAGRANGE. Su fórmula es directa y
      explícita: P(x) = sum f(xk) lk(x) cumple P(xj) = f(xj) por
      construcción, lo que prueba la existencia sin resolver sistemas.""")


def validar_ejemplos_clase():
    """Comprueba que el código reproduce los ejemplos del apunte."""
    titulo("VALIDACIÓN con los ejemplos de la clase")
    P = lagrange([100, 121, 144], [10, 11, 12])
    print(f"  Lagrange sqrt(115) = {p_evaluar(P, 115):.6f}   (apunte: 10.722756)")
    xs = [0, 0.5, 1]
    t = tabla_diferencias(xs, [math.exp(x) for x in xs])
    print(f"  Newton   e^0.3     = {newton_progresivo(xs, t, 0.3):.6f}   (apunte: 1.338732)")
    xs3 = [Fraction(v) for v in (-4, 0, 4)]
    f = lambda x: Fraction(1) / (1 + x * x)
    df = lambda x: Fraction(-2 * x) / (1 + x * x) ** 2
    H = hermite(xs3, [f(x) for x in xs3], [df(x) for x in xs3])
    print(f"  Hermite  H(x)      = {p_texto(H)}   (apunte: x^4/289 - 33x^2/289 + 1)")


if __name__ == "__main__":
    validar_ejemplos_clase()
    ejercicio_1()
    ejercicio_2()
    v = ejercicio_3()
    ejercicio_4(v)
    ejercicio_5()
    ejercicio_6()
