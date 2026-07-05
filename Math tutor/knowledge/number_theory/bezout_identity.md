---
title: Bézout's Identity
aliases:
  - Bezout Identity
category: Number Theory
difficulty: High School
keywords:
  - gcd
  - linear combination
related:
  - euclidean_algorithm
  - diophantine_equations
---
# Bézout's Identity

## Summary

Bézout's Identity states that the greatest common divisor of two integers can always be expressed as their integer linear combination.

---

# Statement

For integers

\[
a,b,
\]

there exist integers

\[
x,y
\]

such that

\[
\boxed{
ax+by=\gcd(a,b).
}
\]

---

# Consequences

The equation

\[
ax+by=c
\]

has integer solutions if and only if

\[
\gcd(a,b)\mid c.
\]

---

# Example

Find integers

\[
x,y
\]

such that

\[
30x+18y=6.
\]

Using the Extended Euclidean Algorithm,

one solution is

\[
x=-1,\qquad y=2.
\]

---

# Applications

- Modular inverses
- Diophantine equations
- Chinese Remainder Theorem

---

# Related Concepts

- Euclidean Algorithm
- GCD