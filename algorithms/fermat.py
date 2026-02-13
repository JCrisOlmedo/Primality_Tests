import random

#-------------------------------------- FERMAT --------------------------
def fermat(n, k=5):
    """
    Test de no primalidad de Fermat.
    
    Args:
        n: El número a probar primo.
        k: Número de iteraciones (más iteraciones = mayor precisión).
    
    Devuelve:
        True si n es posiblemente primo, Falso si n es compuesto.
    """
    # Casos borde
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Realizamos k iteraciones del test
    for _ in range(k):
        # Elegimos un testigo aleatorio a en el rango [2, n-1]
        a = random.randint(2, n - 1)
        
        # Comprobamos si a^(n-1) = 1 (mod n)
        if pow(a, n - 1, n) != 1:
            # n es definitivamente compuesto
            return False
    
    # n es probablemente primo
    return True