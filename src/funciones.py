from typing import List, Optional 

def promedio_notas(notas: List[float], validar_rango: bool = True) -> Optional[float]: """ Calcula el promedio de una lista de notas. 

Args: 
   notas: lista de números (int/float) representando notas. 
   validar_rango: si True, verifica que cada nota esté en [0, 5] y lanza ValueError si no. 
 
Returns: 
   El promedio como float, o None si la lista está vacía. 
 
Raises: 
   ValueError: si algún elemento no es convertible a float o (si validar_rango=True) 
               alguna nota está fuera del rango [0, 5]. 
""" 
if not notas: 
   return None 
 
total = 0.0 
cuenta = 0 
 
for i, n in enumerate(notas): 
   try: 
       num = float(n) 
   except (TypeError, ValueError): 
       raise ValueError(f"Elemento en posición {i} no es un número válido: {n!r}") 
   if validar_rango and not (0.0 <= num <= 5.0): 
       raise ValueError(f"Nota fuera de rango [0,5] en posición {i}: {num}") 
   total += num 
   cuenta += 1 
 

return total / cuenta