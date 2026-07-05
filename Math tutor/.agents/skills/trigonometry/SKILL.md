---
name: trigonometry
description: Use this skill when the user asks about trigonometric functions, angle sum/difference formulas, double/half angle identities, sine and cosine rules, trigonometric values, or solving trigonometric equations.
---

# Trigonometry Skill

## Goal

Provide accurate trigonometric simplifications, angle calculations, and equation solutions using established trigonometric identities.

## Knowledge

- Grounding files under `knowledge/trigonometry/`:
  - `angle_sum_and_difference.md`
  - `cosine_rule.md`
  - `double_angle_formula.md`
  - `half_angle_formula.md`
  - `sine_rule.md`
  - `trigonometric_equations.md`
  - `trigonometric_functions.md`
  - `trigonometric_identities.md`
  - `trigonometric_values.md`

## Instructions

1. Identify the trigonometric operation required (simplifying an expression, finding triangle angles/sides, or solving an equation).
2. Load the corresponding identities from the knowledge base.
3. If solving a triangle:
   - Determine if the Sine Rule ($\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$) or Cosine Rule ($a^2 = b^2 + c^2 - 2bc \cos A$) is appropriate based on given sides and angles.
4. If solving a trigonometric equation:
   - Find the general solution (e.g., $x = \theta + 2k\pi$ or $x = (\pi - \theta) + 2k\pi$ for sine equations).
   - If a specific interval (e.g., $[0, 2\pi]$) is given, find all specific solutions in that interval.
5. Show every substitution and division clearly, paying attention to signs in different quadrants.

## Output Format

1. **Trigonometric Concept**: Title heading.
2. **Identities Used**: List the trigonometric formulas and identities to be applied.
3. **Step-by-Step Derivation**: Detailed line-by-line trigonometric transformations.
4. **General Solutions / Specific Solutions**: Clearly demarcated general equations and domain-restricted values.

## Script Integration

For simplifying trigonometric expressions and solving trigonometric equations symbolically, utilize:
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\symbolic_math.py`
- Usage:
  * Solve trigonometric equation: `python symbolic_math.py solve "<equation>" [variable]` (e.g., `python symbolic_math.py solve "sin(x) = 1/2" x`)
  * Simplify trigonometric expression: `python symbolic_math.py simplify "<expression>"` (e.g., `python symbolic_math.py simplify "sin(x)**2 + cos(x)**2"`)

## Constraints

- Never divide by a trigonometric term (e.g., $\cos x$) without checking if it can be zero, which would cause division-by-zero or loss of roots.
- Pay attention to unit circle quadrants when evaluating inverse trigonometric functions.
- Always use LaTeX math formatting.
