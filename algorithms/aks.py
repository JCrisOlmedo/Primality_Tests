

""" Juan Cristóbal Olmedo Moreno """

import math

#--------------------------  PASO 1  ------------------------------------------
# Comprobar si n = a**b para a en N y b>1.
# Note: Tomamos log_2(n) como cota superior de b, ya que en el caso mínimo 
#       a = 2, y por tanto, n = 2 ^ b => b = log_2(n).

def isZPower(n):
    """
    Verifica si n = a^b para algunos a en N y b > 1.
    
    Usa aritmética entera exacta para evitar errores de precisión flotante.
    Para b=2, utiliza math.isqrt() que es exacto.
    Para otros exponentes, redondea y verifica el resultado.
    
    Complejidad: O(log²(n))
    """
    # Iteramos hasta log₂(n) usando bit_length (más eficiente que log2)
    for b in range(2, n.bit_length()):
        # Para b=2, usamos math.isqrt que calcula la raíz cuadrada entera exacta
        if b == 2:
            a = math.isqrt(n)
        else:
            # Para otros exponentes, redondeamos el resultado flotante
            # para manejar pequeños errores de precisión
            a = round(n ** (1 / b))
        
        # Verificación exacta: comprobamos si a^b = n
        # Esto evita cualquier problema de precisión flotante
        if a ** b == n:
            return True
    
    return False

#--------------------------  PASO 2  ------------------------------------------
# Encontrar el mínimo r tal que o_r(n) > log^2(n), siendo o_r(n) = order(n) en Z/rZ.
# Lemma 4.8. r =< ceil(log^5(n)).
    
def findR(n):
    kBound = math.log2(n)**2
    nextR = True
    r = 1
    while nextR == True:
        nextR = False
        r += 1
        k = 0
        while k <= kBound and nextR == False:
             k = k+1
             power = pow(n,k,r)
             if power == 1 or power == 0:
                 nextR = True
    return r

#--------------------------  PASO 5  ------------------------------------------

def phi(r):
    """
    Calcula la función de Euler φ(r), que cuenta cuántos números en [1, r]
    son coprimos con r.
    
    Utiliza la fórmula: φ(n) = n * ∏(1 - 1/p) para todos los factores primos p de n.
    Complejidad: O(√r) en lugar de O(r log r) de la versión ingenua.
    """
    result = r
    p = 2
    
    # Factorizamos r y aplicamos la fórmula
    while p * p <= r:
        # Si p divide a r
        if r % p == 0:
            # Eliminamos todos los factores de p
            while r % p == 0:
                r //= p
            # Aplicamos la fórmula: result *= (1 - 1/p) = result * (p-1) / p
            result = result // p * (p - 1)
        p += 1
    
    # Si r > 1, entonces r es un factor primo
    if r > 1:
        result = result // r * (r - 1)
    
    return result


# Estas funciones funcionan bien para todos los inputs, pero se van a usar siempre cuando n > r.

# Algoritmo de exponeciación rápida modular para polinomios para hacer (X + a)^n (mod X^r - 1, n).
def polyPow(base,power,r):
    x = []
    a = base[0]
    
    for i in range(len(base)):
        x.append(0)             # Rellenamos la lista con 0's hasta el grado del polinomio base.
    x[0] = 1                    # Cambiamos el término independiente x por 1: x = [1,0,0,...].
    n = power                   # Fijamos n.
    
    #Exponenciación rápida del polinomio base.
    while power > 0:        
        if power % 2 == 1:              # Si power es impar: 
            x = polyMult(x,base,n,r)       # x = x * base 
        base = polyMult(base,base,n,r)     # base = base^2
        power = power // 2              # power = power//2

    # Resta del polinomio potencia y (X^n - a)
    x[0] = x[0] - a                 # Restamos el t.i. de base al de x.
    x[(n%r)] = x[(n%r)] - 1         # Restamos 1 en el (n % r)-ésimo coeficiente.
    return(x)    
    

# Multiplicación modular de polinomios para calcular p(x)*q(x) (mod X^r - 1, n).
def polyMult(a,b,n,r):
    x = []                              
    for i in range(len(a)+len(b)-1):
        x.append(0)
    for i in range(len(a)):
        for j in range(len(b)):
            x[(i+j) % r] = x[(i+j) % r] + a[(i)] * b[(j)]   # Multiplicamos los coeficientes de ambos polinomios.
            x[(i+j) % r] = x[(i+j) % r] % n                 # Reducimos módulo n
    for i in range(r,len(x)):                               # Eliminamos el resto de coeficientes que no se han usado. 
        x=x[:-1]        
    return x


# --------------------------------- AKS ---------------------------------
def AKS(n):
    # Casos marginales:
    if n == 2:
        return "PRIME"
    elif n % 2 == 0:
        return "COMPOSITE"
    elif n < 10000:
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return "COMPOSITE"

    # Paso 1:
    if isZPower(n):
        return "COMPOSITE"

    # Paso 2:
    r = findR(n)
    
    # Paso 3 (n <= r):
    for a in range(2, r):
        if math.gcd(a,n) > 1 and math.gcd(a,n) < n:
            return "COMPOSITE"
    
    # Paso 4:
    if n <= r:
        return "PRIME"
    
    # Paso 5:    
    for a in range(1, math.floor( (phi(r))**(1/2) * math.log2(n) )):
        x = polyPow([a,1], n, r)
        if any(x):
            return 'COMPOSITE'
    return 'PRIME'