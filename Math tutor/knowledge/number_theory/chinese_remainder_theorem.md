---
title: Chinese Remainder Theorem
aliases:
  - CRT
category: Number Theory
difficulty: High School
keywords:
  - congruence
  - modular arithmetic
related:
  - bezout_identity
---
# Chinese Remainder Theorem

## Summary

The Chinese Remainder Theorem allows multiple congruences with pairwise coprime moduli to be solved simultaneously.

---

# Statement

Suppose

\[
m_1,m_2,\ldots,m_n
\]

are pairwise coprime.

Then the system

\[
x\equiv a_i\pmod{m_i}
\]

has exactly one solution modulo

\[
M=m_1m_2\cdots m_n.
\]

---

# Solving Procedure

1. Compute

\[
M=\prod m_i.
\]

2. Compute

\[
M_i=\frac{M}{m_i}.
\]

3. Find

\[
N_i
\]

such that

\[
M_iN_i\equiv1\pmod{m_i}.
\]

4. Compute

\[
x
=
\sum
a_iM_iN_i
\pmod M.
\]

---

# Example

Solve

\[
x\equiv2\pmod3
\]

\[
x\equiv3\pmod5
\]

The solution is

\[
\boxed{x\equiv8\pmod{15}.}
\]

---

# Applications

- Cryptography
- Calendar computations
- Modular arithmetic

---

# Common Mistakes

- Using CRT when moduli are not pairwise coprime.

---

# Related Concepts

- Bézout Identity
- Euclidean Algorithm