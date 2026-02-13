""" Juan Cristóbal Olmedo Moreno """

import math

#--------------------------  BRUTE FORCE  ------------------------------------------
# Prueba simple de primalidad por fuerza bruta

def isBruteForcePrime(n):
    """
    Verifica si n es primo mediante fuerza bruta.
    Comprueba divisibilidad por todos los números desde 2 hasta √n.
    
    Complejidad: O(√n)
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Comprobamos divisibilidad por números impares hasta √n
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True
