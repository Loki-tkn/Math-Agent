---
title: Multiplicative Order
aliases:
  - Order Modulo n
category: Number Theory
difficulty: Olympiad
keywords:
  - order
  - modular arithmetic
related:
  - primitive_root
  - fermats_little_theorem
---
# Multiplicative Order

## Definition

Let

\[
\gcd(a,n)=1.
\]

The multiplicative order of

\[
a
\]

modulo

\[
n
\]

is the smallest positive integer

\[
k
\]

such that

\[
\boxed{
a^k\equiv1\pmod n.
}
\]

---

# Properties

- The order divides

\[
\varphi(n).
\]

- It always exists when

\[
\gcd(a,n)=1.
\]

---

# Example

Modulo

\[
7,
\]

\[
2^3=8\equiv1\pmod7.
\]

Therefore

\[
\operatorname{ord}_7(2)=3.
\]

---

# Applications

- Primitive roots
- Cryptography
- Cyclic groups