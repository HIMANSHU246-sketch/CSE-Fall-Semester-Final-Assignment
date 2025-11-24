# Question No. 01.
# Write a function factorial(n) that calculates the factorial of a non-negative integer n (n!).

def factorial_iterative(n):
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

print(factorial_iterative(5))




# Question No. 02.
# Write a function is_palindrome(n) that checks if a number reads the same forwards and backwards.

def is_palindrome_recursive(n, temp=None):
    if temp is None:
        temp = n
    if n == 0:
        return True
    if n % 10 != temp // (10 ** (len(str(temp)) -1)):
        return False
    return is_palindrome_recursive(n // 10, temp % (10 ** (len(str(temp)) - 1)))

print(is_palindrome_recursive(121))
print(is_palindrome_recursive(123))




# Question No. 03.
#  Write a function mean_of_digits(n) that returns the average of all digits in a number.

def mean_of_digits(n):
    digits = [int(d) for d in str(n)]
    return sum(digits) / len(digits)

print(mean_of_digits(12345))




# Question No. 04.
# Write a function digital_root(n) that repeatedly sums the digits of a number until a single digit is obtained.

def digital_root(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

print(digital_root(9875))




# Question No. 05.
# Write a function is_abundant(n) taht returns True if the sum of proper divisors of n is greater than n.

def is_abundant(n):
    if n < 1:
        return False
    proper_divisors_sum = 1
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            proper_divisors_sum += i
            if i != n // i:
                proper_divisors_sum += n // i
    return proper_divisors_sum > n

print(is_abundant(12))
print(is_abundant(10))




# Question No. 06.
# Write a function is_deficient(n) that returns True if the sum of proper divisors of n is less than n.

def is_deficient(n):
    if n <= 0:
        return False 

    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum < n

examples = [6, 8, 10, 15, 27]
results = {num: is_deficient(num) for num in examples}
print(results)




# Question No. 07.
# Write a function for harshad number is_harshad(n) that checks if a number is divisible by the sum of its digits.

def is_harshad(n):
    if n <= 0:
        return False 
    digits_sum = sum(int(digit) for digit in str(n))
    return n % digits_sum == 0

examples = [18, 19, 21, 1729, 123]
results = {num: is_harshad(num) for num in examples}
print(results)




# Question No. 08.
# Write a function is_automorphic(n) that checks if a number's square ends with the number itself.

def is_automorphic(n):
    square = n ** 2
    return str(square).endswith(str(n))

examples = [5, 6, 25, 76, 7, 13]
results = {num: is_automorphic(num) for num in examples}
print(results)




# Question No. 09.
# Write a function is_pronic(n) that checks if a number is the product of two consecutive integers.

def is_pronic(n):
    if n < 0:
        return False

    i = 0
    while i * (i + 1) <= n:
        if i * (i + 1) == n:
            return True
        i += 1
    return False

examples = [0, 2, 6, 12, 20, 30, 42, 7, 15]
results = {num: is_pronic(num) for num in examples}
print(results)




# Question No. 10.
# Write a function prime_factors(n) that returns the list of prime factors of a number.

def prime_factors(n):
    factors = []

    while n % 2 == 0:
        factors.append(2)
        n //= 2

    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2

    if n > 2:
        factors.append(n)

    return factors

examples = [12, 18, 45, 84, 97]
results = {num: prime_factors(num) for num in examples}
print(results)
    



# Queastion No. 11.
# Write a function count_distinct_prime_factors(n) that returns how many unique prime factors a number has.

import math

def count_distinct_prime_factors(n):
    prime_factors = set()
    while n % 2 == 0:
        prime_factors.add(2)
        n //= 2
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            prime_factors.add(i)
            n //= i
    if n > 2:
        prime_factors.add(n)
    return len(prime_factors)

result = count_distinct_prime_factors(60)
print(result)




# Question No. 12.
# Write a function is_prime_power(n) that checks if a number can be expressed as pk where p is prime and k ≥ 1.

import math

def is_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(num)) + 1, 2):
        if num % i == 0:
            return False
    return True

def is_prime_power(n):
    if n < 2:
        return False
        
    if is_prime(n):
        return True
    for k in range(2, int(math.log2(n)) + 2):
        p = round(n ** (1.0 / k))
    
        for candidate in [p-1, p, p+1]:
            if candidate > 1 and candidate ** k == n and is_prime(candidate):
                return True
    return False
print(is_prime_power(27))   
print(is_prime_power(18))   
print(is_prime_power(7))   
print(is_prime_power(36))  




# Question No. 13.
# Write a function is_mersenne_prime(p) that checks if 2p - 1 is a prime number (given that p is prime). 

import math

def is_prime(n):
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def is_mersenne_prime(p):
    m = 2 ** p - 1
    return is_prime(m)
print(is_mersenne_prime(7)) 
print(is_mersenne_prime(11))




# Question No. 14.
# Write a function twin_primes(limit) that generates all twin prime pairs up to a given limit.

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def twin_primes(limit):
    twins = []
    for p in range(2, limit - 1):
        if is_prime(p) and is_prime(p + 2):
            twins.append((p, p + 2))
    return twins
print(twin_primes(50))




# Question No. 15.
# Write a function Number of Divisors (d(n)) count_divisors(n) that returns how many positive divisors a number has.

import math

def count_divisors(n):
    if n <= 0:
        return 0 
    count = 0
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            count += 1 
            if i != n // i:
                count += 1 
    return count
print(count_divisors(12)) 




# Question No. 16.
# Write a function aliquot_sum(n) that returns the sum of all proper divisors of n (divisors less than n).

def aliquot_sum(n):
    if n < 2:
        return 0
    total = 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            total += i
            if i != n // i and n // i != n:
                total += n // i
    return total

examples = [12, 15, 28, 1, 6]
for x in examples:
    print(f"aliquot_sum({x}) = {aliquot_sum(x)}")




# Question No. 17.
# Write a function are_amicable(a, b) that checks if two numbers are amicable (sum of proper divisors of a equals b and vice versa).

def aliquot_sum(n):
    if n < 2:
        return 0
    total = 1
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            total += i
            if i != n // i and n // i != n:
                total += n // i
    return total

def are_amicable(a, b):
    return aliquot_sum(a) == b and aliquot_sum(b) == a

pairs = [(220, 284), (1184, 1210), (10, 20), (5020, 5564)]
for x, y in pairs:
    print(f"are_amicable({x}, {y}) = {are_amicable(x, y)}")




# Question No. 18.
# Write a function multiplicative_persistence(n) that counts how many steps until a number's digits multiply to a single digit.

def multiplicative_persistence(n):
    steps = 0
    while n >= 10:
        product = 1
        for digit in str(n):
            product *= int(digit)
        n = product
        steps += 1
    return steps

examples = [39, 999, 4, 25]
for x in examples:
    print(f"multiplicative_persistence({x}) = {multiplicative_persistence(x)}")




# Question No. 19.
# Write a function is_highly_composite(n) that checks if a number has more divisors than any smaller number.

def count_divisors(n):
    count = 0
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            count += 2 if i != n // i else 1
    return count

def is_highly_composite(n):
    if n < 1:
        return False
    n_div = count_divisors(n)
    for i in range(1, n):
        if count_divisors(i) >= n_div:
            return False
    return True

examples = [1, 2, 4, 6, 12, 15, 24, 30, 36, 48]
for x in examples:
    print(f"is_highly_composite({x}) = {is_highly_composite(x)}")




# Question No. 20.
# Write a function for Modular Exponentiation mod_exp(base, exponent, modulus) that efficiently calculates (baseexponent) % modulus.

def mod_exp(base, exponent, modulus):
    if modulus == 1:
        return 0
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent // 2
        base = (base * base) % modulus
    return result

examples = [
    (2, 5, 13),
    (3, 200, 50),
    (10, 0, 7),
    (5, 3, 13),
    (7, 256, 13),
]

for b, e, m in examples:
    print(f"mod_exp({b}, {e}, {m}) = {mod_exp(b, e, m)}")




# Question No. 21.
# Write a function Modular Multiplicative Inverse mod_inverse(a, m) that finds the number x such that (a * x) ≡ 1 mod m.

def mod_inverse(a, m):
    
    def egcd(a, b):
        if a == 0:
            return (b, 0, 1)
        else:
            g, y, x = egcd(b % a, a)
            return (g, x - (b // a) * y, y)
        
    g, x, y = egcd(a, m)
    if g != 1:
        raise ValueError("Modular inverse does not exist (numbers not coprime)")
    else: 
        return x % m
    
result = mod_inverse(3, 11)
print(result)




# Question No. 22.
# Write a function chinese Remainder Theorem Solver crt(remainders, moduli) that solves a system of congruences x ≡ ri mod mi.

def gcd_extended(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def crt(remainders, moduli):
    # Compute the product of all moduli
    prod = 1
    for m in moduli:
        prod *= m

    result = 0
    for rem, mod in zip(remainders, moduli):
        # Calculate partial product
        p = prod // mod
        # Find modular inverse of p mod m
        _, inv, _ = gcd_extended(p, mod)
        inv = inv % mod
        # Add contribution to the result
        result += rem * p * inv

    # Return the smallest non-negative solution
    return result % prod

rem = [2, 3, 1]
mods = [3, 4, 5]
print("Solution x:", crt(rem, mods))




# Question No. 23.
# Write a function Quadratic Residue Check is_quadratic_residue(a, p) that checks if x2 ≡ a mod p has a solution.

def is_quadratic_residue(a, p):
    # Euler's Criterion to check quadratic residue for prime p
    if a == 0:
        return True # Zero is always a quadratic residue
    return pow(a, (p - 1) // 2, p) == 1

a = 10
p = 13
result = is_quadratic_residue(a, p)
print(f"{a} is quadratic residue mod {p}: {result}")




# Question No. 24.
# Write a function order_mod(a, n) that finds the smallest positive integer k such that ak ≡ 1 mod n.

def order_mod(a, n):
    from math import gcd
    if gcd(a, n) != 1:
        return -1
    
    k = 1
    power = a % n
    while power != 1:
        power = (power * a) % n
        k += 1
    return k

a = 3
n = 7
print(f"The order of {a} modulo {n} is: {order_mod(a, n)}")




# Question No. 25.
# Write a function Fibonacci Prime Check is_fibonacci_prime(n) that checks if a number is both Fibonacci and prime.

import math

def is_prime(num):
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def is_fibonacci(num):
    # A number n is Fibonacci if and only if one or both of (5*n^2 + 4) or (5*n^2 - 4) is a perfect square
    def is_perfect_square(x):
        s = int(math.isqrt(x))
        return s * s == x
    
    return is_perfect_square(5 * num * num + 4) or is_perfect_square(5 * num * num - 4)

def is_fibonacci_prime(n):
    return is_fibonacci(n) and is_prime(n)

num = 89
print(f"Is {num} a Fibonacci prime? {is_fibonacci_prime(num)}")




# Question No. 26.
# Write a function Lucas Numbers Generator lucas_sequence(n) that generates the first n Lucas numbers (similar to Fibonacci but starts with 2, 1).

def lucas_sequence(n):
    if n <= 0:
        return []
    if n == 1:
        return [2]
    seq = [2, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq

print(lucas_sequence(10))
print(lucas_sequence(15))




# Question No. 27.
# Write a function for Perfect Powers Check is_perfect_power(n) that checks if a number can be expressed as ab where a > 0 and b > 1.


def is_perfect_power(n):
    if n <= 1:
        return False
    from math import log2, isclose
    max_b = int(log2(n)) + 1
    for b in range(2, max_b + 1):
        a = round(n ** (1 / b))
        if a > 1 and isclose(a ** b, n):
            return True
        return False
    
examples = [4, 8, 9, 10, 27, 28, 32, 81, 100, 101]
for x in examples:
    print(f"{x} -> {is_perfect_power(x)}")




# Question No. 28.
# Write a function Collatz Sequence Length collatz_length(n) that returns the number of steps for n to reach 1 in the Collatz conjecture.

def collatz_length(n):
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps

examples = [6, 12, 19, 27]
for x in examples:
    print(f"collatz_length({x}) = {collatz_length(x)}")




# Question No. 29.
# Write a function Polygonal Numbers polygonal_number(s, n) that returns the n-th s-gonal number.

def polygonal_number(s, n):
    return int(((s - 2) * n * (n - 1)) / 2 + n)

print("7th triangular number (s=3):", polygonal_number(3, 7))
print("6th square number (s=4):", polygonal_number(4, 6))
print("4th pentagonal number (s=5):", polygonal_number(5, 4))
print("8th hexagonal number (s=6):", polygonal_number(6, 8))




# Question No. 30.
# Write a function Carmichael Number Check is_carmichael(n) that checks if a composite number n satisfies an−1 ≡ 1 mod n for all a coprime to n.

from math import gcd, isqrt

def prime_factors(n):
    factors = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.add(d)
            n //= d
        else:
            d += 1 if d == 2 else 2
    if n > 1:
        factors.add(n)
    return factors

def is_sequarefree(n):
    for p in prime_factors(n):
        if (n // p) % p == 0:
            return False
    return True

def is_carmichael(n):
    if n < 2 or all(n % p != 0 for p in range(2, isqrt(n) + 1) if n % p == 0):
        return False
    if not is_sequarefree(n):
        return False
    prime_divs = prime_factors(n)
    for p in prime_divs:
        if (n - 1) % (p - 1) != 0:
            return False
    return True

examples = [561, 1105, 1729, 2465, 2821, 8911, 15841, 17, 20]
for x in examples:
    print(f"{x}: {is_carmichael(x)}")




# Question No. 31.
# Implement the probabilistic Miller-Rabin test is_prime_miller_rabin(n, k) with k rounds.

import random

def is_prime_miller_rabin(n, k):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
        
    def check(a, d, n, r):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            return True
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                return True
        return False
    
    for _ in range(k):
        a = random.randint(2, n - 2)
        if not check(a, d, n, r):
            return False
    return True

examples = [2, 3, 5, 10, 17, 19, 20, 561, 1105]
for num in examples:
    print(f"{num}: {is_prime_miller_rabin(num, 5)}")




# Question No. 32.
# Implement pollard_rho(n) for integer factorization using Pollard's rho algorithm.

import random
from math import gcd

def pollard_rho(n):
    if n % 2 == 0:
        return 2
    x = random.randint(2, n - 1)
    y = x
    c = random.randint(1, n - 1)
    d = 1

    f = lambda x: (x * x + c) % n

    while d == 1:
        x = f(x)
        y = f(f(y))
        d = gcd(abs(x - y), n)
        if d == n:
            return pollard_rho(n)
    return d

n = 8051
factor = pollard_rho(n)
print(f"A non-trivial factor of {n} is {factor}")




# Question No. 33.
# Write a function zeta_approx(s, terms) that approximates the Riemann zeta function ζ(s) using the first 'terms' of the series.

def zeta_approx(s, terms):
    total = 0.0
    for n in range(1, terms + 1):
        total += 1 / (n ** s)
    return total

print("zeta_approx(2, 1000):", zeta_approx(2, 1000))
print("zeta_approx(3, 1000):", zeta_approx(3, 1000))
print("zeta_approx(1.5, 1000):", zeta_approx(1.5, 1000))




# Question. No. 34.
# Write a function Partition Function p(n) partition_function(n) that calculates the number of distinct ways to write n as a sum of positive integers.

class PartitionFunction:
    def __init__(self):
        self.memo = {0: 1}

    def __call__(self, n):
        if n < 0:
            return 0
        if n in self.memo:
            return self.memo[n]
        total = 0
        k = 1
        while True:
            pent1 = k * (3 * k - 1) // 2
            pent2 = k * (3 * k + 1) // 2
            if pent1 > n and pent2 > n:
                break
            sign = -1 if k % 2 == 0 else 1
            if pent1 <= n:
                total += sign * self(n - pent1)
            if pent2 <= n:
                total += sign * self(n - pent2)
            k += 1
        self.memo[n] = total
        return total

partition_function = PartitionFunction()

n = 10
print(f"Number of partitions of {n} is {partition_function(n)}")




# Question No. 35.
# Write a function called euler_phi(n) that calculates Euler's Totient Function, φ(n).\
# This function counts the number of integers up to n that are coprime with n (i.e., numbers k for which gcd(n, k) = 1).

import math

def euler_phi(n):
    count = 0
    for k in range(1, n+1):
        if math.gcd(n, k) == 1:
            count += 1
    return count

print(euler_phi(10))




# Question No. 36.
# Write a function called mobius(n) that calculates the Möbius function, μ(n). The function is defined as:
# -μ(n) = 1 if n is a square-free positive integer with an even number of prime factors.
# -μ(n) = -1 if n is a square-free positive integer with an odd number of prime factors.
# -μ(n) = 0 if n has a squared prime factor.

def mobius(n):
    prime_factors = set()
    i = 2
    m = n
    while i * i <= m:
        count = 0
        while n % i == 0:
            n //= i
            count += 1
        if count > 1:
            return 0
        if count == 1:
            prime_factors.add(i)
        i += 1
    if n > 1:
        prime_factors.add(n)
    if len(prime_factors) % 2 == 0:
        return 1 if len(prime_factors) > 0 or m == 1 else 1
    else:
        return -1

print(mobius(10))




# Question No. 37.
# Write a function called divisor_sum(n) that calculates the sum of all positive divisors of n (including 1 and n itself).
# This is often denoted by σ(n).

def divisor_sum(n):
    return sum(i for i in range(1, n+1) if n % i == 0)

print(divisor_sum(10))




# Question No. 38.
# Write a function called prime_pi(n) that approximates the prime-counting function, π(n).
# This function returns the number of prime numbers less than or equal to n.

def is_prime(k):
    if k < 2:
        return False
    for i in range(2, int(k ** 0.5) + 1):
        if k % i == 0:
            return False
    return True

def prime_pi(n):
    return sum(1 for k in range(2, n+1) if is_prime(k))

print(prime_pi(10))




# Question No. 39.
# Write a function called legendre_symbol(a, p) that calculates the Legendre symbol (a/p), which is a useful function in quadratic reciprocity.
# It is defined for an odd prime p and an integer a not divisible by p as:
# -(a/p) = 1 if a is a quadratic residue modulo p (i.e., there exists an integer x such that x² = a (mod p)).
# -(a/p) = -1 if a is a quadratic non-residue modulo p.

def legendre_symbol(a, p):
    
    ls = pow(a, (p -1) // 2, p)
    if ls == p - 1:
        return -1
    else:
        return ls

print(legendre_symbol(2, 7))












