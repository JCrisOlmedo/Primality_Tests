import random
#-------------------------------------- MILLER-RABIN --------------------------
def miller_rabin(n, k=5):
    """
    Test de primalidad de Miller-Rabin.
    
    Args:
        n: El número a probar primo
        k: Número de iteraciones (más iteraciones = mayor precisión)
    
    Devuelve:
        True si n es probablemente primo, False si n es compuesto
    """
    # Casos borde
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    # Escribimos n-1 como 2^r * d donde d es impar
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    
    # Realizamos k iteraciones del test
    for _ in range(k):
        # Elegimos un testigo aleatorio a en el rango [2, n-2]
        a = random.randint(2, n - 2)
        
        # Calculamos x = a^d mod n
        x = pow(a, d, n)
        
        # Si x = 1 o x = n-1, continuamos a la siguiente iteración
        if x == 1 or x == n - 1:
            continue
        
        # Elevamos x al cuadrado repetidamente r-1 veces
        composite = True
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                composite = False
                break
        
        # Si nunca encontramos n-1, n es compuesto
        if composite:
            return False
    
    # n es probablemente primo
    return True

