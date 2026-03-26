import math

class OptimizadorUnidimensional:
    def __init__(self, a, b, precision):
        self.a = a
        self.b = b
        self.precision = precision

    def optimizar(self, funcion):
        n = int((self.b - self.a) / self.precision)
        delta = (self.b - self.a) / n

        x_min = self.a
        f_min = funcion(self.a)

        for i in range(1, n + 1):
            x = self.a + i * delta
            fx = funcion(x)

            if fx < f_min:
                f_min = fx
                x_min = x

        return x_min, f_min, n


def ejecutar_prueba(nombre, funcion_str, funcion, a, b, precision):
    print("=" * 60)
    print(f" {nombre}")
    print("=" * 60)
    print(f"Funcion: {funcion_str}")
    print(f"Intervalo: [{a}, {b}]")
    print(f"Precision: {precision}")
    print("-" * 60)

    optimizador = OptimizadorUnidimensional(a, b, precision)
    x_opt, f_min, iteraciones = optimizador.optimizar(funcion)

    print("Resultados:")
    print(f"x optimo ≈ {x_opt:.6f}")
    print(f"f(x optimo) ≈ {f_min:.6f}")
    print(f"Iteraciones: {iteraciones}")

    print("\nInterpretacion:")
    print(f"El valor minimo de la función en el intervalo ocurre cerca de x = {x_opt:.4f}")
    print("-" * 60)
    print("\n")


if __name__ == "__main__":

    precision = 0.001

    ejecutar_prueba(
        nombre="Caso 1: Funcion Cuadratica",
        funcion_str="f(x) = x² - 4x + 4",
        funcion=lambda x: x**2 - 4*x + 4,
        a=0,
        b=5,
        precision=precision
    )

    ejecutar_prueba(
        nombre="Caso 2: Funcion Trigonométrica",
        funcion_str="f(x) = x + sen(x)",
        funcion=lambda x: x + math.sin(x),
        a=0,
        b=10,
        precision=precision
    )

    ejecutar_prueba(
        nombre="Caso 3: Funcion Polinomial",
        funcion_str="f(x) = x⁴ - 14x³ + 60x² - 70x",
        funcion=lambda x: x**4 - 14*x**3 + 60*x**2 - 70*x,
        a=0,
        b=5,
        precision=precision
    )