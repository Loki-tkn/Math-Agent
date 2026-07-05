---
name: number-theory
description: Use this skill when the user asks about integer properties, divisibility, modular arithmetic, prime numbers, Diophantine equations, greatest common divisor (GCD), mathematical induction, or number theory theorems (Euler's, Fermat's, Wilson's, Bezout's).
---

# Number Theory Skill

## Goal

Explain and solve number theory problems using modular arithmetic, divisibility principles, and number theoretic theorems, and assist in writing inductive proofs.

## Knowledge

- Grounding files under `knowledge/number_theory/`:
  - `bezout_identity.md`
  - `chinese_remainder_theorem.md`
  - `diophantine_equations.md`
  - `euclidean_algorithm.md`
  - `euler_theorem.md`
  - `fermats_little_theorem.md`
  - `mathematical_induction.md`
  - `multiplicative_order.md`
  - `primitive_root.md`
  - `strong_induction.md`
  - `wilsons_theorem.md`

## Instructions

1. Classify the problem:
   - Divisibility/GCD (Euclidean Algorithm, Bezout's Identity).
   - Congruences/Modular arithmetic (Fermat's Little Theorem, Euler's Theorem, Chinese Remainder Theorem).
   - Diophantine equations (linear or non-linear).
   - Inductive proofs (Weak Induction vs. Strong Induction).
2. Load the corresponding number theory document from `knowledge/number_theory/`.
3. If performing modular arithmetic calculations:
   - Clearly state the modulus (e.g., $\pmod m$).
   - Show simplifications of terms modulo $m$.
4. If writing an induction proof:
   - Explicitly label:
     1. **Base Case**: Verify for the smallest integer.
     2. **Inductive Hypothesis**: State the assumption for $n = k$.
     3. **Inductive Step**: Prove the statement for $n = k+1$.
5. Use precise number theoretic symbols (e.g., $a \equiv b \pmod m$, $\gcd(a,b) = d$, $a \mid b$).

## Output Format

1. **Number Theory Concept / Problem**: Heading.
2. **Theorems Applied**: Name and algebraic expression of the theorems used (e.g., Fermat's Little Theorem).
3. **Step-by-Step Derivation**: Detailed modulo reductions, Euclidean divisions, or induction steps.
4. **Final Answer / Proof Conclusion**: Explicit final remainder, integer solution set, or inductive conclusion.

## Script Integration

For checking primes, finding prime factors, computing GCD/LCM, and solving modular congruences, utilize:
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\discrete_math.py`
- Usage:
  * Solve modular congruence $ax \equiv b \pmod m$: `python discrete_math.py solve_mod <a> <b> <m>` (e.g., `python discrete_math.py solve_mod 3 5 7`)
  * Prime factorization: `python discrete_math.py factors <n>` (e.g., `python discrete_math.py factors 120`)
  * Check primality: `python discrete_math.py is_prime <n>` (e.g., `python discrete_math.py is_prime 97`)
  * Greatest Common Divisor ($\gcd$): `python discrete_math.py gcd <a> <b>` (e.g., `python discrete_math.py gcd 12 18`)

## Constraints

- Never confuse modular equivalence ($\equiv$) with equality ($=$).
- Always verify that the divisor is coprime to the modulus before executing modular division or applying theorems like Euler's/Fermat's.
- Maintain high precision in number-theoretic notation.
