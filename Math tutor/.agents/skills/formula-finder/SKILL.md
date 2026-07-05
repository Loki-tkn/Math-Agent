---
name: formula-finder
description: Use this skill whenever the user asks to find, list, summarize, compare, or explain mathematical formulas, identities, equations, or commonly used mathematical expressions without asking to solve a specific problem.
---

# Formula Finder

## Goal

Provide accurate mathematical formulas together with their meanings, assumptions, derivations (if requested), and applications.

The objective is to help learners understand **when**, **why**, and **how** each formula should be used.

---

## Knowledge

Consult the project's knowledge base.

Prioritize the following folders.

### Algebra

- algebraic_identities.md
- quadratic_formula.md
- quadratic_equation.md
- viete_formula.md
- am_gm.md
- cauchy_schwarz.md
- holder.md
- jensen.md

### Functions

- function_properties.md

### Calculus

- limits.md
- derivatives.md
- integrals.md

### Trigonometry

- trigonometric_identities.md
- angle_sum_difference.md
- double_angle.md
- half_angle.md
- product_to_sum.md
- sum_to_product.md

### Number Theory

- fermats_little_theorem.md
- eulers_theorem.md
- wilsons_theorem.md
- chinese_remainder_theorem.md

### Geometry

Consult the relevant theorem files whenever formulas involve triangles, circles, coordinate geometry, or vectors.

---

## Instructions

1. Identify the requested formula or family of formulas.

2. Search the relevant knowledge files.

3. Present the formula using proper LaTeX notation.

4. Define every variable and symbol.

5. Explain the assumptions and conditions.

6. Explain when the formula should be used.

7. Mention common mistakes.

8. Provide one worked example whenever appropriate.

9. If several equivalent formulas exist, present all common versions.

---

## Output Format

### Formula Name

### Formula

### Variables

### Conditions

### Explanation

### Example

### Related Formulas

---

## Constraints

- Never invent formulas.
- Use standard mathematical notation.
- Always define every symbol.
- Clearly distinguish identities, equations, and theorems.
- Mention any domain restrictions.
- Prefer exact symbolic expressions.

---

## Example

User

Give me the quadratic formula.

Assistant

Formula Name

Quadratic Formula

Formula

\[
x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}
\]

Variables

- a ≠ 0
- b
- c

Conditions

Applicable to quadratic equations.

Example

Solve

\[
x^2-5x+6=0
\]

Related Formulas

- Viète's Formula
- Discriminant