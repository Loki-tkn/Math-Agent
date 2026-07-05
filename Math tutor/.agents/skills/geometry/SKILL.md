---
name: geometry
description: Use this skill when the user asks about classical geometry, geometric proofs, triangle similarity, or properties of circles, lines, and polygons, referencing major geometric theorems.
---

# Geometry Skill

## Goal

Provide rigorous geometric explanations and step-by-step proofs using classical geometric theorems.

## Knowledge

- Grounding files under `knowledge/geometry/theorems/`:
  - `apollonius_theorem.md`
  - `cevas_theorem.md`
  - `eulers_line.md`
  - `menelaus_theorem.md`
  - `nine_point_circle.md`
  - `power_of_a_point.md`
  - `ptolemys_theorem.md`
  - `pythagorean_theorem.md`
  - `radical_axis.md`
  - `similar_triangles.md`
  - `stewarts_theorem.md`
  - `thales_theorem.md`

## Instructions

1. Identify the geometric configuration (e.g., triangle, circle, secants, collinear points, concurrent lines) in the user's problem.
2. Select the appropriate classical geometric theorem from the knowledge base (e.g., Ceva's for concurrency, Menelaus's for collinearity, Ptolemy's for cyclic quadrilaterals).
3. Clearly state the preconditions of the theorem (e.g., "let $ABC$ be a triangle, and $D, E, F$ be points on sides...").
4. Formulate the proof or calculation step by step, using LaTeX notation for ratios and segments (e.g., $\frac{AF}{FB} \cdot \frac{BD}{DC} \cdot \frac{CE}{EA} = 1$).
5. Accompany the algebraic manipulations with clear geometric reasoning (e.g., "by similar triangles $ADE \sim ABC$").

## Output Format

1. **Geometric Problem / Theorem**: Heading with target concept.
2. **Preconditions**: Explicit listing of geometric assumptions and configurations.
3. **Theorem Statement**: The algebraic expression of the theorem.
4. **Proof / Calculation Steps**: Detailed, line-by-line derivation showing segment ratios, angle chasing, or algebraic expansions.
5. **Conclusion**: Final geometric result or proof completion (e.g., "Thus, points $X, Y, Z$ are collinear").

## Constraints

- Always clearly list the endpoints of segments and triangles to avoid notation confusion.
- Do not make assumptions about drawings (like assuming an angle is $90^\circ$ or lines are parallel) unless explicitly given in the preconditions.
- Always use LaTeX math notation.