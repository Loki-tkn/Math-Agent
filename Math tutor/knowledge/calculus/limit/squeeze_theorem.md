---
title: Squeeze Theorem
aliases:
  - Sandwich Theorem
category: Calculus
difficulty: High School
keywords:
  - squeeze theorem
  - limit
related:
  - limits
---
# Squeeze Theorem

## Summary

The Squeeze Theorem determines the limit of a function trapped between two functions having the same limit.

---

# Statement

Suppose

\[
g(x)\le f(x)\le h(x)
\]

for all

\[
x
\]

near

\[
a.
\]

If

\[
\lim_{x\to a}g(x)
=
\lim_{x\to a}h(x)
=
L,
\]

then

\[
\boxed{
\lim_{x\to a}f(x)=L.
}
\]

---

# Example

Evaluate

\[
\lim_{x\to0}
x\sin\frac1x.
\]

Since

\[
-1\le
\sin\frac1x
\le1,
\]

we obtain

\[
-|x|
\le
x\sin\frac1x
\le
|x|.
\]

Both bounds approach

\[
0,
\]

therefore

\[
\boxed{
\lim_{x\to0}
x\sin\frac1x
=
0.
}
\]

---

# Applications

- Trigonometric limits
- Oscillating functions
- Proofs involving limits

---

# Related Concepts

- Limits
- Continuity