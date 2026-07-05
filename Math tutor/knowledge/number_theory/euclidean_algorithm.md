---
title: Euclidean Algorithm
category: Number Theory
difficulty: High School
keywords:
  - gcd
  - euclid
related:
  - bezout_identity
---
# Euclidean Algorithm

## Summary

The Euclidean Algorithm efficiently computes the greatest common divisor (GCD) of two integers.

---

# Algorithm

Repeatedly apply

\[
a=bq+r,
\]

where

\[
0\le r<b.
\]

Replace

\[
(a,b)
\]

by

\[
(b,r)
\]

until

\[
r=0.
\]

The final nonzero remainder is

\[
\gcd(a,b).
\]

---

# Example

Find

\[
\gcd(84,30).
\]

\[
84=30\cdot2+24
\]

\[
30=24+6
\]

\[
24=6\cdot4.
\]

Therefore

\[
\boxed{\gcd(84,30)=6.}
\]

---

# Complexity

The Euclidean Algorithm runs in

\[
O(\log n)
\]

time.

---

# Applications

- GCD computation
- Modular inverse
- Bézout Identity

---

# Related Concepts

- Extended Euclidean Algorithm