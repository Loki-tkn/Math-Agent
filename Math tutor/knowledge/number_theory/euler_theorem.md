---
title: Euler's Theorem
category: Number Theory
difficulty: High School
keywords:
  - euler
  - phi
related:
  - fermats_little_theorem
---
# Euler's Theorem

## Summary

Euler's Theorem generalizes Fermat's Little Theorem to any positive integer modulus.

---

# Statement

If

\[
\gcd(a,n)=1,
\]

then

\[
\boxed{
a^{\varphi(n)}
\equiv1
\pmod n
}
\]

where

\[
\varphi(n)
\]

is Euler's Totient Function.

---

# Special Case

If

\[
n=p
\]

is prime,

then

\[
\varphi(p)=p-1,
\]

so Euler's Theorem becomes Fermat's Little Theorem.

---

# Example

Compute

\[
3^{100}\pmod{10}.
\]

Since

\[
\varphi(10)=4,
\]

\[
100\equiv0\pmod4,
\]

thus

\[
3^{100}\equiv1\pmod{10}.
\]

---

# Applications

- RSA Cryptography
- Modular arithmetic
- Number theory

---

# Related Concepts

- Euler Totient Function
- Fermat's Little Theorem