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


def validar_ejemplos_clase():
    """Comprueba que el código reproduce los ejemplos del apunte."""
    titulo("VALIDACIÓN con los ejemplos de la clase")
    xs = [0, 0.5, 1]
    t = tabla_diferencias(xs, [math.exp(x) for x in xs])
    print(f"  Newton   e^0.3     = {newton_progresivo(xs, t, 0.3):.6f}   (apunte: 1.338732)")


if __name__ == "__main__":
    validar_ejemplos_clase()
    v = ejercicio_3()
    ejercicio_4(v)