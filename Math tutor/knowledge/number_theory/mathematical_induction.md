---
title: Mathematical Induction
aliases:
  - Induction Proof
category: Number Theory
difficulty: High School
keywords:
  - induction
  - proof
related:
  - strong_induction
---
# Mathematical Induction

## Summary

Mathematical induction is a proof technique used to establish statements that hold for every positive integer.

---

# Principle

To prove

\[
P(n)
\]

for all

\[
n\ge n_0,
\]

prove:

## Base Case

Show

\[
P(n_0)
\]

is true.

---

## Inductive Hypothesis

Assume

\[
P(k)
\]

is true.

---

## Inductive Step

Show

\[
P(k)
\Longrightarrow
P(k+1).
\]

---

# Example

Prove

\[
1+2+\cdots+n
=
\frac{n(n+1)}2.
\]

The proof follows directly by induction.

---

# Applications

- Sequences
- Divisibility
- Inequalities
- Algorithms

---

# Common Mistakes

- Forgetting the base case.
- Assuming

\[
P(k+1)
\]

instead of proving it.