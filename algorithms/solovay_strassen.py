import random
#-------------------------------------- SOLOVAY-STRASSEN --------------------------
def jacobi_symbol(a, n):
    """
    Calcula el símbolo de Jacobi (a/n).
    
    Args:
        a: El numerador
        n: El denominador (debe ser un entero positivo impar)
    
    Devuelve:
        El valor del símbolo de Jacobi: -1, 0, o 1
    """
    if n <= 0 or n % 2 == 0:
        raise ValueError("n debe ser un entero positivo impar")
    
    a = a % n
    result = 1
    
    while a != 0:
        # Eliminamos factores de 2
        while a % 2 == 0:
            a //= 2
            # Si n ≡ 3 o 5 (mod 8), cambiamos el signo
            if n % 8 in [3, 5]:
                result = -result
        
        # Intercambiamos a y n usando reciprocidad cuadrática
        a, n = n, a
        # Si ambos ≡ 3 (mod 4), cambiamos el signo
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        
        a = a % n
    
    return result if n == 1 else 0


def solovay_strassen(n, k=5):
    """
    Test de primalidad de Solovay-Strassen.
    
    Args:
        n: El número a probar primo
        k: Número de iteraciones (más iteraciones = mayor precisión)
    
    Devuelve:
        True si n es probablemente primo, False si n es compuesto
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
        
        # Calculamos el símbolo de Jacobi (a/n)
        x = jacobi_symbol(a, n)
        
        # Si mcd(a, n) > 1, n es compuesto
        if x == 0:
            return False
        
        # Comprobamos si a^((n-1)/2) = (a/n) (mod n)
        # Convertimos el símbolo de Jacobi a forma modular: -1 -> n-1, 1 -> 1
        if pow(a, (n - 1) // 2, n) != x % n:
            # n es definitivamente compuesto
            return False
    
    # n es probablemente primo
    return True
