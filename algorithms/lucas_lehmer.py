
#-------------------------------------- LUCAS-LEHMER --------------------------
def lucas_lehmer(p):
    """
    Test de primalidad de Lucas-Lehmer para números de Mersenne.
    Determina si M_p = 2^p - 1 es primo.
    
    Args:
        p: El exponente del número de Mersenne (debe ser primo)
    
    Devuelve:
        True si 2^p - 1 es primo, False en caso contrario
    
    Nota:
        Python 3.8+ utiliza internamente algoritmos eficientes de multiplicación
        para enteros grandes, incluyendo Karatsuba y variantes optimizadas.
        Para números extremadamente grandes (> 10^9 dígitos), se podría usar
        la librería gmpy2 que implementa GMP con algoritmos tipo Schönhage-Strassen.
    """
    # Casos especiales
    if p == 2:
        return True  # M_2 = 3 es primo
    if p < 2:
        return False
    
    # Calculamos M_p = 2^p - 1
    # Para p grande, esto ya utiliza algoritmos eficientes en Python
    mersenne = (1 << p) - 1  # Equivalente a 2^p - 1
    
    # Inicializamos la secuencia de Lucas-Lehmer: s_0 = 4
    s = 4
    
    # Iteramos p-2 veces: s_{i+1} = (s_i^2 - 2) mod M_p
    for _ in range(p - 2):
        # La operación s^2 mod mersenne usa multiplicación rápida internamente
        # En Python 3.8+, esto es O(n^1.58) para números moderados
        # y mejor para números muy grandes
        s = (s * s - 2) % mersenne
    
    # M_p es primo si y solo si s_{p-2} = 0
    return s == 0
