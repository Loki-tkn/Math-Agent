---
title: Limits
aliases:
  - Limit
  - Limit of a Function
  - Limit of a Sequence
category: Calculus
difficulty: High School
keywords:
  - limit
  - lim
  - infinity
  - continuity
  - indeterminate forms
related:
  - continuity
  - derivative
  - lhopitals_rule
  - squeeze_theorem
---
# Limits

## Summary

A limit describes the behavior of a function or sequence as the input approaches a particular value or infinity. Limits are the foundation of calculus and are essential for defining continuity, derivatives, and integrals.

---

# Definition

Let

\[
f(x)
\]

be a function defined near

\[
x=a.
\]

We say

\[
\lim_{x\to a}f(x)=L
\]

if the values of

\[
f(x)
\]

can be made arbitrarily close to

\[
L
\]

whenever

\[
x
\]

is sufficiently close to

\[
a.
\]

---

# Notation

Finite limit

\[
\lim_{x\to a}f(x)=L
\]

Right-hand limit

\[
\lim_{x\to a^+}f(x)
\]

Left-hand limit

\[
\lim_{x\to a^-}f(x)
\]

Limit at infinity

\[
\lim_{x\to\infty}f(x)
\]

Infinite limit

\[
\lim_{x\to a}f(x)=\infty
\]

---

# Existence of Limits

A limit exists if and only if

\[
\lim_{x\to a^-}f(x)
=
\lim_{x\to a^+}f(x).
\]

---

# Basic Limit Laws

Suppose

\[
\lim_{x\to a}f(x)=L,
\]

and

\[
\lim_{x\to a}g(x)=M.
\]

Then

Addition

\[
\lim(f+g)=L+M
\]

Subtraction

\[
\lim(f-g)=L-M
\]

Multiplication

\[
\lim(fg)=LM
\]

Division

\[
\lim\frac{f}{g}
=
\frac LM,
\qquad
M\ne0
\]

Power

\[
\lim[f(x)]^n=L^n
\]

---

# Fundamental Limits

## Limit of a Constant

\[
\lim_{x\to a}c=c
\]

---

## Identity Function

\[
\lim_{x\to a}x=a
\]

---

## Polynomial

\[
\lim_{x\to a}P(x)=P(a)
\]

---

## Rational Function

If

\[
Q(a)\ne0,
\]

then

\[
\lim_{x\to a}
\frac{P(x)}{Q(x)}
=
\frac{P(a)}{Q(a)}
\]

---

## Trigonometric Limit

\[
\boxed{
\lim_{x\to0}
\frac{\sin x}{x}
=
1
}
\]

---

## Exponential Limit

\[
\boxed{
\lim_{x\to\infty}
\left(1+\frac1x\right)^x
=e
}
\]

---

# Indeterminate Forms

Common indeterminate forms include

\[
\frac00
\]

\[
\frac\infty\infty
\]

\[
0\cdot\infty
\]

\[
\infty-\infty
\]

\[
0^0
\]

\[
1^\infty
\]

\[
\infty^0
\]

These forms require additional techniques to evaluate.

---

# Methods for Evaluating Limits

## Direct Substitution

Applicable when the function is continuous.

---

## Factorization

Factor expressions to eliminate common factors.

Example

\[
\frac{x^2-1}{x-1}
=
\frac{(x-1)(x+1)}{x-1}
=x+1.
\]

---

## Rationalization

Multiply by the conjugate when radicals are present.

Example

\[
\sqrt{x+1}-1.
\]

---

## Common Denominator

Combine fractions before evaluating.

---

## Squeeze Theorem

If

\[
g(x)
\le
f(x)
\le
h(x)
\]

and

\[
\lim g(x)
=
\lim h(x)
=
L,
\]

then

\[
\lim f(x)
=
L.
\]

---

## L'Hôpital's Rule

If the limit has the form

\[
\frac00
\]

or

\[
\frac\infty\infty,
\]

then

\[
\lim
\frac{f(x)}{g(x)}
=
\lim
\frac{f'(x)}{g'(x)}
\]

provided the conditions of L'Hôpital's Rule are satisfied.

---

# Examples

### Example 1

\[
\lim_{x\to2}(3x+1)
=7
\]

---

### Example 2

\[
\lim_{x\to1}
\frac{x^2-1}{x-1}
=
2
\]

---

### Example 3

\[
\lim_{x\to0}
\frac{\sin x}{x}
=
1
\]

---

# Applications

Limits are used to

- Define continuity
- Define derivatives
- Define definite integrals
- Analyze asymptotic behavior
- Study infinite sequences and series

---

# Common Mistakes

- Confusing

\[
f(a)
\]

with

\[
\lim_{x\to a}f(x).
\]

- Assuming substitution always works.

- Ignoring one-sided limits.

- Misusing L'Hôpital's Rule.

---

# Practice Problems

1.

\[
\lim_{x\to3}(2x+5)
\]

2.

\[
\lim_{x\to1}
\frac{x^2-1}{x-1}
\]

3.

\[
\lim_{x\to0}
\frac{\sin3x}{x}
\]

4.

\[
\lim_{x\to\infty}
\frac{5x^2+1}{2x^2-7}
\]

5.

\[
\lim_{x\to0}
\frac{\sqrt{1+x}-1}{x}
\]

---

# Related Concepts

- Continuity
- Derivatives
- Integrals
- Squeeze Theorem
- L'Hôpital's Rule
- Infinite Series