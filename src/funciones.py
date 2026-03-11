from typing import List, Optional

def maxima_nota(notas: List[float], validar_rango: bool = True) -> Optional[float]:
    """
    Devuelve la nota máxima de la lista.

    - Si la lista está vacía devuelve None.
    - Convierte cada elemento a float; si no es convertible lanza ValueError.
    - Si validar_rango=True verifica que cada nota esté en [0,5] y lanza ValueError si no.
    """

    if not notas:
        return None

    max_val: Optional[float] = None

    for i, n in enumerate(notas):
        try:
            num = float(n)
        except (TypeError, ValueError):
            raise ValueError(f"Elemento en posición {i} no es un número válido: {n!r}")

        if validar_rango and not (0.0 <= num <= 5.0):
            raise ValueError(f"Nota fuera de rango [0,5] en posición {i}: {num}")

        if (max_val is None) or (num > max_val):
            max_val = num

    return max_val