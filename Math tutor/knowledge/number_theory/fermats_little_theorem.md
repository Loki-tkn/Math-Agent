---
title: Fermat's Little Theorem
aliases:
  - FLT
category: Number Theory
difficulty: High School
keywords:
  - modular arithmetic
  - prime
  - congruence
related:
  - euler_theorem
---
# Fermat's Little Theorem

## Summary

Fermat's Little Theorem is one of the most fundamental results in number theory. It provides a simple way to compute large powers modulo a prime number.

---

# Statement

Let

\[
p
\]

be a prime number.

If

\[
p\nmid a,
\]

then

\[
\boxed{
a^{p-1}\equiv1\pmod p
}
\]

Equivalent form

\[
\boxed{
a^p\equiv a\pmod p
}
\]

for every integer

\[
a.
\]

---

# Conditions

- \(p\) must be prime.
- In the first form,

\[
\gcd(a,p)=1.
\]

---

# Example

Compute

\[
3^{100}\pmod7.
\]

Since

\[
3^6\equiv1\pmod7,
\]

\[
100=6\cdot16+4,
\]

therefore

\[
3^{100}
\equiv
3^4
\equiv81
\equiv4
\pmod7.
\]

---

# Applications

- Fast modular exponentiation
- Cryptography
- Olympiad Number Theory

---

# Common Mistakes

- Applying the theorem when the modulus is not prime.
- Forgetting the coprimality condition.

---

# Related Concepts

- Euler's Theorem
- Modular Arithmetic
- Euler Totient Function