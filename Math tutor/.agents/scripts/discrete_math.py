import math
import sys

def factorial(n):
    """Returns the factorial of n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)

def permutations(n, k):
    """Returns the number of permutations of n items taken k at a time."""
    if n < 0 or k < 0 or k > n:
        return 0
    return math.perm(n, k)

def combinations(n, k):
    """Returns the number of combinations of n items taken k at a time."""
    if n < 0 or k < 0 or k > n:
        return 0
    return math.comb(n, k)

def gcd(a, b):
    """Returns the greatest common divisor of a and b."""
    return math.gcd(a, b)

def lcm(a, b):
    """Returns the least common multiple of a and b."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)

def is_prime(n):
    """Returns True if n is a prime number, False otherwise."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def prime_factors(n):
    """Returns a list of prime factors of n."""
    factors = []
    if n < 1:
        return factors
    # Divide out 2s
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    # Divide out odd numbers
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2
    if n > 1:
        factors.append(n)
    return factors

def extended_gcd(a, b):
    """Returns (gcd, x, y) such that ax + by = gcd(a, b)."""
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def solve_modular_congruence(a, b, m):
    """Solves the congruence ax = b (mod m). Returns the general solution as (x0, step)."""
    g, x, y = extended_gcd(a, m)
    if b % g != 0:
        return None  # No solution
    # Particular solution
    x0 = (x * (b // g)) % m
    if x0 < 0:
        x0 += m
    step = m // g
    return x0, step

def main():
    if len(sys.argv) < 3:
        print("Usage: python discrete_math.py <command> <args...>")
        print("Commands: factorial, perm, comb, gcd, lcm, is_prime, factors, solve_mod")
        sys.exit(1)
        
    cmd = sys.argv[1].lower()
    args = [int(x) for x in sys.argv[2:]]
    
    if cmd == "factorial":
        print(factorial(args[0]))
    elif cmd == "perm":
        print(permutations(args[0], args[1]))
    elif cmd == "comb":
        print(combinations(args[0], args[1]))
    elif cmd == "gcd":
        print(gcd(args[0], args[1]))
    elif cmd == "lcm":
        print(lcm(args[0], args[1]))
    elif cmd == "is_prime":
        print(is_prime(args[0]))
    elif cmd == "factors":
        print(prime_factors(args[0]))
    elif cmd == "solve_mod":
        res = solve_modular_congruence(args[0], args[1], args[2])
        if res is None:
            print("No solution")
        else:
            print(f"x = {res[0]} + {res[1]}k (mod {args[2]})")
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)

if __name__ == "__main__":
    main()
