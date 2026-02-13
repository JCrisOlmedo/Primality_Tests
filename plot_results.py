"""
Genera gráficas para comparar el rendimiento de los algoritmos de prueba de primalidad
"""

import time
import math
import matplotlib.pyplot as plt
from algorithms.aks import AKS
from algorithms.brute_force import isBruteForcePrime
from algorithms.fermat import fermat
from algorithms.lucas_lehmer import lucas_lehmer
from algorithms.rabin_miller import miller_rabin
from algorithms.solovay_strassen import solovay_strassen

# Números de prueba
TEST_NUMBERS = [
    2, 3, 4, 5, 10, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    97, 100, 101, 121, 127, 128, 997, 1000, 1009, 10007, 100003,
    1000003, 1000033, 1000037, 1000039, 1000081, 1000099, 
    10000019, 10000079, 10000139, 10000169, 10000259, 10000273,
    100000007, 100000037, 100000039, 100000049, 100000081, 100000123,
    1000000007, 1000000009, 1000000021, 1000000033, 1000000087, 1000000093,
    10000000019, 10000000033, 10000000061, 10000000069, 10000000097, 10000000099,
    100000000003, 100000000019, 100000000049, 100000000081, 100000000087, 100000000093,
    1000000000007, 1000000000009, 1000000000039, 1000000000061, 1000000000087, 1000000000093
]

# Números más pequeños para brute force
BRUTE_FORCE_NUMBERS = [
    2, 3, 4, 5, 10, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    97, 100, 101, 121, 127, 128, 997, 1000, 1009, 10007, 100003
]

# Números muy pequeños para AKS (es polinomial, así que puede manejar números más grandes)
AKS_NUMBERS = [
    2, 3, 4, 5, 10, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    97, 100, 101, 121, 127, 128, 997, 1000, 1009, 10007, 100003,
    1000003, 1000033, 1000037, 1000039, 1000081, 1000099,
    10000019, 10000079, 10000139, 10000169, 10000259, 10000273,
    100000007, 100000037, 100000039, 100000049, 100000081, 100000123
]

def collect_data():
    """Recoge datos de tiempos para todos los algoritmos"""
    
    results = {
        'numbers': TEST_NUMBERS[:],
        'bits': [],
        'brute_force_time': [],
        'brute_force_per_bit': [],
        'aks_time': [],
        'aks_per_bit': [],
        'fermat_time': [],
        'fermat_per_bit': [],
        'miller_rabin_time': [],
        'miller_rabin_per_bit': [],
        'solovay_strassen_time': [],
        'solovay_strassen_per_bit': []
    }
    
    print("Recolectando datos para gráficas...")
    
    # Procesar todos los números en TEST_NUMBERS
    for n in TEST_NUMBERS:
        bits = n.bit_length() if n > 0 else 1
        results['bits'].append(bits)
        
        # Brute Force (solo para números pequeños)
        if n in BRUTE_FORCE_NUMBERS:
            print(f"  - Brute Force para {n}...")
            start = time.time()
            isBruteForcePrime(n)
            elapsed = time.time() - start
            time_per_bit = elapsed / bits if bits > 0 else 0
            results['brute_force_time'].append(elapsed)
            results['brute_force_per_bit'].append(time_per_bit)
        else:
            results['brute_force_time'].append(None)
            results['brute_force_per_bit'].append(None)
        
        # AKS (solo para números muy pequeños)
        if n in AKS_NUMBERS:
            print(f"  - AKS para {n}...")
            start = time.time()
            try:
                result = AKS(n)
                elapsed = time.time() - start
                time_per_bit = elapsed / bits if bits > 0 else 0
                results['aks_time'].append(elapsed)
                results['aks_per_bit'].append(time_per_bit)
            except Exception as e:
                print(f"    ERROR en AKS: {e}")
                results['aks_time'].append(None)
                results['aks_per_bit'].append(None)
        else:
            results['aks_time'].append(None)
            results['aks_per_bit'].append(None)
        
        # Fermat
        print(f"  - Fermat para {n}...")
        start = time.time()
        fermat(n, k=10)
        elapsed = time.time() - start
        time_per_bit = elapsed / bits if bits > 0 else 0
        results['fermat_time'].append(elapsed)
        results['fermat_per_bit'].append(time_per_bit)
        
        # Miller-Rabin
        print(f"  - Miller-Rabin para {n}...")
        start = time.time()
        miller_rabin(n, k=10)
        elapsed = time.time() - start
        time_per_bit = elapsed / bits if bits > 0 else 0
        results['miller_rabin_time'].append(elapsed)
        results['miller_rabin_per_bit'].append(time_per_bit)
        
        # Solovay-Strassen
        print(f"  - Solovay-Strassen para {n}...")
        try:
            start = time.time()
            solovay_strassen(n, k=10)
            elapsed = time.time() - start
            time_per_bit = elapsed / bits if bits > 0 else 0
            results['solovay_strassen_time'].append(elapsed)
            results['solovay_strassen_per_bit'].append(time_per_bit)
        except Exception as e:
            print(f"    ERROR en Solovay-Strassen: {e}")
            results['solovay_strassen_time'].append(None)
            results['solovay_strassen_per_bit'].append(None)
    
    return results

def plot_results(results):
    """Genera gráfica de tiempo vs bits"""
    
    # Preparar datos filtrando None
    brute_force_indices = [i for i, t in enumerate(results['brute_force_time']) if t is not None]
    aks_indices = [i for i, t in enumerate(results['aks_time']) if t is not None]
    solovay_strassen_indices = [i for i, t in enumerate(results['solovay_strassen_time']) if t is not None]
    
    brute_force_bits = [results['bits'][i] for i in brute_force_indices]
    brute_force_times = [results['brute_force_time'][i] for i in brute_force_indices]
    
    aks_bits = [results['bits'][i] for i in aks_indices]
    aks_times = [results['aks_time'][i] for i in aks_indices]
    
    solovay_strassen_bits = [results['bits'][i] for i in solovay_strassen_indices]
    solovay_strassen_times = [results['solovay_strassen_time'][i] for i in solovay_strassen_indices]
    
    fig = plt.figure(figsize=(12, 8))
    ax = plt.subplot(1, 1, 1)
    
    # Gráfica: Tiempo vs Bits
    ax.scatter(brute_force_bits, brute_force_times, label='Brute Force', marker='o', s=80, alpha=0.7)
    ax.scatter(aks_bits, aks_times, label='AKS', marker='x', s=100, linewidths=2.5, alpha=0.7)
    ax.scatter(results['bits'], results['fermat_time'], label='Fermat', marker='s', s=80, alpha=0.7)
    ax.scatter(results['bits'], results['miller_rabin_time'], label='Miller-Rabin', marker='^', s=80, alpha=0.7)
    ax.scatter(solovay_strassen_bits, solovay_strassen_times, label='Solovay-Strassen', marker='d', s=80, alpha=0.7)
    
    ax.set_xlabel('Número de bits', fontsize=12)
    ax.set_ylabel('Tiempo (segundos)', fontsize=12)
    ax.set_title('Comparación de algoritmos: Tiempo vs Número de bits', fontsize=14, fontweight='bold')
    ax.set_yscale('log')
    ax.legend(fontsize=11, loc='upper left')
    ax.grid(True, alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    plt.savefig('algoritmos_primality.png', dpi=300, bbox_inches='tight')
    print("\n✓ Gráfica guardada como 'algoritmos_primality.png'")
    plt.show()

if __name__ == "__main__":
    print("="*60)
    print("Generador de gráficas de rendimiento")
    print("="*60)
    
    results = collect_data()
    plot_results(results)
    
    print("\n" + "="*60)
    print("¡Gráficas generadas exitosamente!")
    print("="*60)
