"""Calcula el factorial de un número entero no negativo."""


def factorial(n):
    """Devuelve n! usando un ciclo."""
    if n < 0:
        raise ValueError("El factorial no existe para números negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def main():
    entrada = input("Escribe un número entero (0 a 1000): ")
    try:
        numero = int(entrada)
    except ValueError:
        print("Error: debes escribir un número entero.")
        return

    # Validar la entrada evita errores y cálculos que saturen el equipo
    if not 0 <= numero <= 1000:
        print("Error: el número debe estar entre 0 y 1000.")
        return

    print(f"{numero}! = {factorial(numero)}")


if __name__ == "__main__":
    main()
