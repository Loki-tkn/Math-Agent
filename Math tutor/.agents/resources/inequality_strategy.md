# Inequality Proof Strategies

Proving inequalities requires a blend of algebraic transformations, variable substitutions, and application of classical inequalities. This document outlines the primary strategies and workflows.

---

## 1. Classical Inequalities Reference

### A. AM-GM Inequality (Arithmetic Mean - Geometric Mean)
For any non-negative real numbers $a_1, a_2, ..., a_n \ge 0$:
\[
\frac{a_1 + a_2 + \dots + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_n}
\]
* **Equality condition**: Equality holds if and only if $a_1 = a_2 = \dots = a_n$.
* **Typical usage**: Sum of reciprocal variables (e.g., $x + \frac{1}{x} \ge 2$ for $x > 0$).

### B. Cauchy-Schwarz Inequality
For any real numbers $a_1, ..., a_n$ and $b_1, ..., b_n$:
\[
(a_1^2 + a_2^2 + \dots + a_n^2)(b_1^2 + b_2^2 + \dots + b_n^2) \ge (a_1b_1 + a_2b_2 + \dots + a_nb_n)^2
\]
* **Equality condition**: Equality holds if and only if the sequences are proportional: $\frac{a_1}{b_1} = \frac{a_2}{b_2} = \dots = \frac{a_n}{b_n}$.
* **Typical usage**: Proving bounds on linear combinations given sum of squares.

### C. Jensen's Inequality
For a convex function $f$ and real numbers $x_1, ..., x_n$ in its domain:
\[
f\left(\frac{x_1 + x_2 + \dots + x_n}{n}\right) \le \frac{f(x_1) + f(x_2) + \dots + f(x_n)}{n}
\]
*(Note: Reverse the inequality if the function $f$ is concave.)*
* **Typical usage**: Trigonometric inequalities (e.g., maximizing $\sin A + \sin B + \sin C$ for angles in a triangle using the concavity of $\sin(x)$).

---

## 2. Structural Strategies

### A. Difference Method (Direct Factoring)
To prove $A \ge B$, construct the difference $A - B$ and show it is non-negative by:
1. Completing the square: e.g., $x^2 - 2xy + y^2 = (x-y)^2 \ge 0$.
2. Factoring into a product of terms whose signs are known.

### B. Ravi Substitution (For Triangles)
If an inequality involves sides $a, b, c$ of a triangle $ABC$:
1. Substitute:
   \[
   a = y + z, \quad b = z + x, \quad c = x + y
   \]
   where $x, y, z > 0$ are positive real numbers.
2. Expand the inequality in terms of the independent positive variables $x, y, z$.

### C. Normalization
If the inequality is **homogeneous** (i.e., scaling all variables by a constant $k$ doesn't change the inequality, e.g., $a^2 + b^2 \ge ab$), you can assume a constraint to simplify calculations:
* Assume $a + b + c = 1$
* Assume $abc = 1$
* Assume $a^2 + b^2 + c^2 = 1$

### D. Cauchy-Schwarz Engel Form (Titu's Lemma)
For positive reals $a_i$ and $x_i$:
\[
\frac{a_1^2}{x_1} + \frac{a_2^2}{x_2} + \dots + \frac{a_n^2}{x_n} \ge \frac{(a_1 + a_2 + \dots + a_n)^2}{x_1 + x_2 + \dots + x_n}
\]
This is extremely useful for simplifying rational algebraic inequalities.
