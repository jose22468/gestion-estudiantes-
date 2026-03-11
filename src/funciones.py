from typing import List

def cantidad_perdidas(notas: List[float]) -> int:
    """
    Devuelve la cantidad de notas menores que 3 (perdidas).

    - Si la lista está vacía devuelve 0.
    - Convierte cada elemento a float; si no es convertible lanza ValueError.
    - No valida rango por defecto (pero podría hacerse si lo deseas).
    """

    if not notas:
        return 0

    contador = 0
    for i, n in enumerate(notas):
        try:
            num = float(n)
        except (TypeError, ValueError):
            raise ValueError(f"Elemento en posición {i} no es un número válido: {n!r}")

        if num < 3.0:
            contador += 1

    return contador