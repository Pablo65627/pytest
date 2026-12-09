from math import sqrt


def raiz_ecuacion_segundo_grado(a: float, b: float, c: float):
    """
    Calcula las raíces reales de una ecuación de segundo grado:

        ax² + bx + c = 0

    Returns:
        None: si no existen soluciones reales o a == 0.
        0: si la única raíz es 0.
        tuple: con las raíces reales.
    """

    if a == 0:
        return None

    if b == 0 and c == 0:
        return 0

    if c == 0:
        return (0, -b / a)  

    

    discriminante = b**2 - 4 * a * c

    if discriminante < 0:
        return None

    raiz_discriminante = sqrt(discriminante)

    resultado1 = (-b + raiz_discriminante) / (2 * a)
    resultado2 = (-b - raiz_discriminante) / (2 * a)

    if resultado1 >= resultado2:
        return (resultado1, resultado2)

    return (resultado2, resultado1)