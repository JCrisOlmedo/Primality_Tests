"""
Test suite para comparar todos los algoritmos de prueba de primalidad
"""

from algorithms.aks import AKS
from algorithms.brute_force import isBruteForcePrime
from algorithms.fermat import fermat
from algorithms.lucas_lehmer import lucas_lehmer
from algorithms.rabin_miller import miller_rabin
from algorithms.solovay_strassen import solovay_strassen
import time
import math

# Números de prueba: algunos primos, algunos compuestos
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

# Números más pequeños para brute force (es muy lento)
BRUTE_FORCE_NUMBERS = [
    2, 3, 4, 5, 10, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    97, 100, 101, 121, 127, 128, 997, 1000, 1009, 10007, 100003
]

# Números de Mersenne para probar lucas_lehmer
MERSENNE_EXPONENTS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

def test_brute_force():
    """Prueba el test de fuerza bruta"""
    print("\n" + "="*80)
    print("BRUTE FORCE PRIMALITY TEST")
    print("="*80)
    print(f"{'N':>10} | {'log₂(n)':>8} | {'Result':>15} | {'Time (s)':>10} | {'Time/bits':>10}")
    print("-" * 80)
    
    total_time = 0
    for n in BRUTE_FORCE_NUMBERS:
        bits = n.bit_length() if n > 0 else 1
        log2n = math.log2(n) if n > 1 else 1
        start = time.time()
        result = isBruteForcePrime(n)
        elapsed = time.time() - start
        total_time += elapsed
        time_per_bit = elapsed / bits if bits > 0 else 0
        print(f"{n:>10d} | {log2n:>8.2f} | {'PRIME' if result else 'COMPOSITE':>15} | {elapsed:>10.6f} | {time_per_bit:>10.8f}")
    print("-" * 80)
    print(f"Total time: {total_time:.6f}s")

def test_fermat():
    """Prueba el test de Fermat"""
    print("\n" + "="*80)
    print("FERMAT PRIMALITY TEST")
    print("="*80)
    print(f"{'N':>10} | {'log₂(n)':>8} | {'Result':>15} | {'Time (s)':>10} | {'Time/bits':>10}")
    print("-" * 80)
    
    total_time = 0
    for n in TEST_NUMBERS:
        bits = n.bit_length() if n > 0 else 1
        log2n = math.log2(n) if n > 1 else 1
        start = time.time()
        result = fermat(n, k=10)
        elapsed = time.time() - start
        total_time += elapsed
        time_per_bit = elapsed / bits if bits > 0 else 0
        print(f"{n:>10d} | {log2n:>8.2f} | {'PROBABLY PRIME' if result else 'COMPOSITE':>15} | {elapsed:>10.6f} | {time_per_bit:>10.8f}")
    print("-" * 80)
    print(f"Total time: {total_time:.6f}s")


def test_miller_rabin():
    """Prueba el test de Miller-Rabin"""
    print("\n" + "="*80)
    print("MILLER-RABIN PRIMALITY TEST")
    print("="*80)
    print(f"{'N':>10} | {'log₂(n)':>8} | {'Result':>15} | {'Time (s)':>10} | {'Time/bits':>10}")
    print("-" * 80)
    
    total_time = 0
    for n in TEST_NUMBERS:
        bits = n.bit_length() if n > 0 else 1
        log2n = math.log2(n) if n > 1 else 1
        start = time.time()
        result = miller_rabin(n, k=10)
        elapsed = time.time() - start
        total_time += elapsed
        time_per_bit = elapsed / bits if bits > 0 else 0
        print(f"{n:>10d} | {log2n:>8.2f} | {'PROBABLY PRIME' if result else 'COMPOSITE':>15} | {elapsed:>10.6f} | {time_per_bit:>10.8f}")
    print("-" * 80)
    print(f"Total time: {total_time:.6f}s")


def test_solovay_strassen():
    """Prueba el test de Solovay-Strassen"""
    print("\n" + "="*80)
    print("SOLOVAY-STRASSEN PRIMALITY TEST")
    print("="*80)
    print(f"{'N':>10} | {'log₂(n)':>8} | {'Result':>15} | {'Time (s)':>10} | {'Time/bits':>10}")
    print("-" * 80)
    
    total_time = 0
    for n in TEST_NUMBERS:
        bits = n.bit_length() if n > 0 else 1
        log2n = math.log2(n) if n > 1 else 1
        try:
            start = time.time()
            result = solovay_strassen(n, k=10)
            elapsed = time.time() - start
            total_time += elapsed
            time_per_bit = elapsed / bits if bits > 0 else 0
            print(f"{n:>10d} | {log2n:>8.2f} | {'PROBABLY PRIME' if result else 'COMPOSITE':>15} | {elapsed:>10.6f} | {time_per_bit:>10.8f}")
        except Exception as e:
            print(f"{n:>10d} -> ERROR: {e}")
    print("-" * 80)
    print(f"Total time: {total_time:.6f}s")


def test_lucas_lehmer():
    """Prueba el test de Lucas-Lehmer"""
    print("\n" + "="*60)
    print("LUCAS-LEHMER PRIMALITY TEST (Mersenne Numbers)")
    print("="*60)
    
    for p in MERSENNE_EXPONENTS:
        mersenne_num = (2 ** p) - 1
        try:
            result = lucas_lehmer(p)
            print(f"M_{p:2d} = 2^{p:2d} - 1 = {mersenne_num:10d} -> {'PRIME' if result else 'COMPOSITE'}")
        except Exception as e:
            print(f"M_{p:2d} = 2^{p:2d} - 1 = {mersenne_num:10d} -> ERROR: {e}")


def test_aks():
    """Prueba el algoritmo AKS"""
    print("\n" + "="*60)
    print("AKS PRIMALITY TEST")
    print("="*60)
    
    # Usamos solo números pequeños para AKS ya que es lento
    small_numbers = [n for n in TEST_NUMBERS if n <= 1000]
    
    for n in small_numbers:
        try:
            start = time.time()
            result = AKS(n)
            elapsed = time.time() - start
            print(f"{n:6d} -> {result:10s} (Time: {elapsed:.6f}s)")
        except Exception as e:
            print(f"{n:6d} -> ERROR: {e}")


def compare_performance():
    """Compara el tiempo de ejecución de todos los algoritmos"""
    print("\n" + "="*150)
    print("PERFORMANCE COMPARISON (Time normalized by number of bits)")
    print("="*150)
    
    comparison_numbers = [2, 3, 5, 11, 13, 97, 100, 121, 1009, 10007, 100003, 1000003, 10000019, 100000007, 1000000007, 10000000019, 100000000003]
    
    print(f"{'N':>15} | {'bits':>6} | {'Brute Force':>14} | {'BF/bits':>10} | {'Fermat':>12} | {'F/bits':>10} | {'Miller-Rabin':>14} | {'MR/bits':>10} | {'Solovay-Str.':>14} | {'SS/bits':>10}")
    print("-" * 150)
    
    for n in comparison_numbers:
        bits = n.bit_length() if n > 0 else 1
        
        # Brute Force timing (solo para números pequeños)
        if n <= 100003:
            start = time.time()
            bf_result = isBruteForcePrime(n)
            bf_time = time.time() - start
            bf_per_bit = bf_time / bits if bits > 0 else 0
        else:
            bf_time = None
            bf_per_bit = None
        bf_time_str = f"{bf_time:.6f}" if bf_time is not None else "SKIPPED"
        bf_per_bit_str = f"{bf_per_bit:.8f}" if bf_per_bit is not None else "---"
        
        # Fermat timing
        start = time.time()
        fermat(n, k=10)
        fm_time = time.time() - start
        fm_per_bit = fm_time / bits if bits > 0 else 0
        
        # Miller-Rabin timing
        start = time.time()
        miller_rabin(n, k=10)
        mr_time = time.time() - start
        mr_per_bit = mr_time / bits if bits > 0 else 0
        
        # Solovay-Strassen timing
        try:
            start = time.time()
            solovay_strassen(n, k=10)
            ss_time = time.time() - start
            ss_per_bit = ss_time / bits if bits > 0 else 0
            ss_str = f"{ss_time:.6f}"
            ss_per_bit_str = f"{ss_per_bit:.8f}"
        except:
            ss_str = "ERROR"
            ss_per_bit_str = "N/A"
        
        print(f"{n:>15} | {bits:>6} | {bf_time_str:>14} | {bf_per_bit_str:>10} | {fm_time:>12.6f} | {fm_per_bit:>10.8f} | {mr_time:>14.6f} | {mr_per_bit:>10.8f} | {ss_str:>14} | {ss_per_bit_str:>10}")


if __name__ == "__main__":
    print("\n" + "#"*60)
    print("# PRIMALITY TEST SUITE")
    print("#"*60)
    
    # Ejecutar todas las pruebas
    test_brute_force()
    test_fermat()
    test_miller_rabin()
    test_solovay_strassen()
    test_lucas_lehmer()
    test_aks()
    compare_performance()
    
    print("\n" + "#"*60)
    print("# TESTS COMPLETED")
    print("#"*60)
