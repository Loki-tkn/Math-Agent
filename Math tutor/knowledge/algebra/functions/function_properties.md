---
title: Function Properties
aliases:
  - Properties of Functions
  - Function Characteristics
category: Calculus
difficulty: High School
keywords:
  - function
  - injective
  - surjective
  - bijective
  - monotonic
  - increasing
  - decreasing
  - continuous
  - differentiable
  - bounded
  - even
  - odd
  - periodic
related:
  - limits
  - derivative
---
# Function Properties

## Summary

A function can possess various mathematical properties that describe its behavior. These properties are essential in algebra, calculus, and higher mathematics.

---

# Monotonic Function

## Definition

A function is **monotonically increasing** on an interval if

\[
x_1 < x_2
\]

implies

\[
f(x_1) \le f(x_2).
\]

It is **strictly increasing** if

\[
f(x_1) < f(x_2).
\]

A function is **monotonically decreasing** if

\[
x_1 < x_2
\]

implies

\[
f(x_1) \ge f(x_2),
\]

and **strictly decreasing** if

\[
f(x_1) > f(x_2).
\]

## Example

\[
f(x)=x^3
\]

is strictly increasing on

\[
(-\infty,\infty).
\]

---

# Injective Function (One-to-One)

## Definition

A function is **injective** if distinct inputs always produce distinct outputs.

Mathematically,

\[
f(x_1)=f(x_2)
\Longrightarrow
x_1=x_2.
\]

Equivalent form:

\[
x_1\ne x_2
\Longrightarrow
f(x_1)\ne f(x_2).
\]

## Example

\[
f(x)=2x+1
\]

is injective.

## Counterexample

\[
f(x)=x^2
\]

is not injective on

\[
\mathbb R
\]

because

\[
f(-1)=f(1)=1.
\]

---

# Surjective Function (Onto)

## Definition

A function

\[
f:A\rightarrow B
\]

is **surjective** if every element of the codomain is the image of at least one element of the domain.

Mathematically,

\[
\forall y\in B,\;
\exists x\in A
\text{ such that }
f(x)=y.
\]

## Example

\[
f(x)=x^3
\]

from

\[
\mathbb R\rightarrow\mathbb R
\]

is surjective.

---

# Bijective Function

## Definition

A function is **bijective** if it is both injective and surjective.

A bijective function always has an inverse function.

## Example

\[
f(x)=3x-2
\]

from

\[
\mathbb R\rightarrow\mathbb R
\]

is bijective.

---

# Continuous Function

## Definition

A function is **continuous** at

\[
x=a
\]

if

\[
\lim_{x\to a}f(x)=f(a).
\]

A function is continuous on an interval if it is continuous at every point in that interval.

## Example

Every polynomial function is continuous on

\[
\mathbb R.
\]

---

# Differentiable Function

## Definition

A function is **differentiable** at

\[
x=a
\]

if the derivative

\[
f'(a)
\]

exists.

Differentiability implies continuity, but continuity does not necessarily imply differentiability.

## Example

\[
f(x)=x^2
\]

is differentiable everywhere.

The function

\[
f(x)=|x|
\]

is continuous but not differentiable at

\[
x=0.
\]

---

# Bounded Function

## Definition

A function is **bounded** if there exists a constant

\[
M>0
\]

such that

\[
|f(x)|\le M
\]

for every

\[
x
\]

in its domain.

## Example

\[
f(x)=\sin x
\]

is bounded because

\[
-1\le\sin x\le1.
\]

---

# Even Function

## Definition

A function is **even** if

\[
f(-x)=f(x).
\]

## Example

\[
f(x)=x^2.
\]

## Property

The graph is symmetric about the y-axis.

---

# Odd Function

## Definition

A function is **odd** if

\[
f(-x)=-f(x).
\]

## Example

\[
f(x)=x^3.
\]

## Property

The graph is symmetric about the origin.

---

# Periodic Function

## Definition

A function is **periodic** if there exists a positive number

\[
T
\]

such that

\[
f(x+T)=f(x)
\]

for every

\[
x.
\]

The smallest positive value of

\[
T
\]

is called the **fundamental period**.

## Example

\[
\sin x
\]

and

\[
\cos x
\]

have period

\[
2\pi.
\]

---

# Lipschitz Continuous Function

## Definition

A function is **Lipschitz continuous** if there exists a constant

\[
L>0
\]

such that

\[
|f(x)-f(y)|
\le
L|x-y|
\]

for all

\[
x,y.
\]

Every Lipschitz continuous function is uniformly continuous.

---

# Relationships

- Strictly monotonic ⇒ Injective
- Bijective ⇔ Injective + Surjective
- Differentiable ⇒ Continuous
- Continuous ⇏ Differentiable
- Continuous on a closed interval ⇒ Bounded
- Continuous on a closed interval ⇒ Attains both maximum and minimum values (Extreme Value Theorem)

---

# Common Mistakes

- Confusing injective and surjective functions.
- Assuming every continuous function is differentiable.
- Assuming every increasing function is bijective.
- Forgetting that injectivity and surjectivity depend on both the domain and the codomain.

---

# Practice Problems

1. Is

\[
f(x)=x^2
\]

injective on

\[
\mathbb R?
\]

2. Is

\[
f(x)=x^3
\]

bijective from

\[
\mathbb R
\]

to

\[
\mathbb R?
\]

3. Give an example of a function that is continuous but not differentiable.

4. Does every strictly increasing function have an inverse?

5. Is

\[
\sin x
\]

injective on

\[
\mathbb R?
\]

Explain your answer.

---

# Related Concepts

- Limits
- Derivatives
- Inverse Functions
- Intermediate Value Theorem
- Extreme Value Theorem
- Mean Value Theorem
- Rolle's Theorem