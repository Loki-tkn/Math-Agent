---
title: Arithmetic Mean - Geometric Mean Inequality
aliases:
  - AM-GM Inequality
  - Arithmetic-Geometric Mean Inequality
category: Algebra
difficulty: High School
keywords:
  - inequality
  - arithmetic mean
  - geometric mean
related:
  - cauchy_schwarz_inequality
---
# Arithmetic Mean - Geometric Mean Inequality

## Summary

The AM-GM Inequality states that the arithmetic mean of non-negative numbers is always greater than or equal to their geometric mean.

---

## Statement

For non-negative real numbers

\[
a,b\ge0
\]

the following inequality holds:

\[
\boxed{\frac{a+b}{2}\ge\sqrt{ab}}
\]

Equality holds if and only if

\[
a=b.
\]

---

## General Form

For

\[
a_1,a_2,\ldots,a_n\ge0
\]

\[
\boxed{
\frac{a_1+a_2+\cdots+a_n}{n}
\ge
\sqrt[n]{a_1a_2\cdots a_n}
}
\]

Equality holds when

\[
a_1=a_2=\cdots=a_n.
\]

---

## Proof

Since

\[
(a-b)^2\ge0
\]

we have

\[
a^2-2ab+b^2\ge0.
\]

Thus,

\[
(a+b)^2\ge4ab.
\]

Taking square roots gives

\[
\frac{a+b}{2}\ge\sqrt{ab}.
\]

---

## Applications

- Finding minimum values
- Optimization problems
- Olympiad inequalities

---

## Example

Find the minimum value of

\[
x+\frac1x,\quad x>0.
\]

By AM-GM,

\[
x+\frac1x\ge2.
\]

Equality holds at

\[
x=1.
\]

---

## Common Mistakes

- Applying AM-GM to negative numbers.
- Forgetting the equality condition.

---

## Related Concepts

- Cauchy-Schwarz Inequality
- Jensen's Inequality