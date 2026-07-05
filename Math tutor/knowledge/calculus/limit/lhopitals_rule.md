---
title: L'Hôpital's Rule
aliases:
  - LHopital Rule
category: Calculus
difficulty: University
keywords:
  - lhopital
  - derivative
  - limits
related:
  - limits
  - derivative
---
# L'Hôpital's Rule

## Summary

L'Hôpital's Rule evaluates limits involving indeterminate forms by differentiating the numerator and denominator.

---

# Statement

Suppose

\[
\lim_{x\to a}
\frac{f(x)}{g(x)}
\]

has the form

\[
\frac00
\]

or

\[
\frac\infty\infty.
\]

If

- both functions are differentiable,

- and

\[
g'(x)\ne0,
\]

then

\[
\boxed{
\lim
\frac{f(x)}{g(x)}
=
\lim
\frac{f'(x)}{g'(x)}
}
\]

provided the latter limit exists.

---

# Example

Evaluate

\[
\lim_{x\to0}
\frac{\sin x}{x}.
\]

Differentiate numerator and denominator.

\[
=
\lim_{x\to0}
\frac{\cos x}{1}
=
1.
\]

---

# Common Indeterminate Forms

\[
\frac00
\]

\[
\frac\infty\infty
\]

Other forms such as

\[
0\cdot\infty,\;
\infty-\infty,\;
1^\infty
\]

must first be transformed.

---

# Applications

- Calculus
- Engineering
- Physics

---

# Common Mistakes

- Applying the rule when the expression is not indeterminate.
- Forgetting to verify differentiability.
- Repeatedly applying the rule unnecessarily.

---

# Related Concepts

- Limits
- Derivatives
- Continuity