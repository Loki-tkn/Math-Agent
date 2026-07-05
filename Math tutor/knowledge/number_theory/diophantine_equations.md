---
title: Linear Diophantine Equations
aliases:
  - Diophantine Equation
category: Number Theory
difficulty: High School
keywords:
  - integer solutions
related:
  - bezout_identity
  - euclidean_algorithm
---
# Linear Diophantine Equations

## Summary

A Diophantine equation is an equation whose solutions are required to be integers.

---

# General Form

The simplest linear Diophantine equation is

\[
\boxed{
ax+by=c.
}
\]

---

# Existence of Solutions

Integer solutions exist if and only if

\[
\boxed{
\gcd(a,b)\mid c.
}
\]

---

# General Solution

Suppose

\[
(x_0,y_0)
\]

is one solution.

Then all solutions are

\[
\boxed{
x=x_0+\frac{b}{d}t,
}
\]

\[
\boxed{
y=y_0-\frac{a}{d}t,
}
\]

where

\[
d=\gcd(a,b)
\]

and

\[
t\in\mathbb Z.
\]

---

# Example

Solve

\[
12x+18y=6.
\]

Since

\[
\gcd(12,18)=6,
\]

solutions exist.

One solution is

\[
x=-1,\qquad y=1.
\]

Hence

\[
x=-1+3t,
\]

\[
y=1-2t.
\]

---

# Applications

- Integer optimization
- Cryptography
- Number Theory Olympiads

---

# Common Mistakes

- Forgetting to check

\[
\gcd(a,b)\mid c.
\]

- Giving only one solution instead of the general solution.

---

# Related Concepts

- Bézout Identity
- Euclidean Algorithm
- Modular Arithmetic