---
name: algebra
description: Use this skill when the query is specifically about basic algebra, algebraic equations (linear, quadratic, symmetric systems), inequalities (AM-GM, Cauchy-Schwarz, etc.), or algebraic expressions and identities.
---

# Algebra Skill

## Goal

Assist users in understanding algebraic concepts, expanding and factoring expressions, solving equations/systems, and proving inequalities.

## Knowledge

- Grounding files:
  - `knowledge/algebra/algebraic_identities.md`
  - `knowledge/algebra/equations/` (quadratic equations, Viete's formula, exponential/logarithmic equations)
  - `knowledge/algebra/inequalities/` (AM-GM, Cauchy-Schwarz, Jensen, Holder, Rearrangement, substitution method, etc.)

## Instructions

1. Identify whether the user's algebraic query is about:
   - Factoring/Expanding an algebraic identity.
   - Solving a quadratic, exponential, or logarithmic equation.
   - Solving systems of equations.
   - Proving or applying algebraic inequalities.
2. Locate the corresponding algebraic reference document in the knowledge base.
3. Guide the user through the mathematical rules applicable to the problem (e.g., polynomial expansion, factoring, algebraic substitutions).
4. For equations: show each algebraic transformation step by step, keeping equations aligned.
5. For inequalities: state the conditions for equality holding and outline the substitution or boundary conditions used.

## Output Format

Explanations must follow this structure:
1. **Target Topic**: Heading indicating the type of algebraic topic.
2. **Core Equations / Identities**: Display formulas or identities to be applied.
3. **Step-by-Step Transformations**:
   - Clear lines of transformations using LaTeX block notation.
   - Accompanying explanation for each algebraic step (e.g., "expanding terms", "substituting variable").
4. **Final Result / Solution Set**: Clearly state the values or simplified expressions.
5. **Equality Conditions (for inequalities)**: State when equality is achieved.

## Script Integration

For symbolic algebraic calculations, factoring, and equation solving, utilize:
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\symbolic_math.py`
- Usage:
  * Solve equation: `python symbolic_math.py solve "<equation>" [variable]` (e.g., `python symbolic_math.py solve "x**2 - 5*x + 6 = 0" x`)
  * Simplify expression: `python symbolic_math.py simplify "<expression>"` (e.g., `python symbolic_math.py simplify "(x-1)**2 + 2*x"`)

## Constraints

- Never perform incorrect algebraic steps (e.g., dividing by zero without checking, introducing extraneous roots without verification).
- Use LaTeX inline `$ ... $` and blocks `\[ ... \]`.
- Check all calculations. Show intermediate factoring steps.
