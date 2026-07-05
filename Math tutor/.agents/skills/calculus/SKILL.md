---
name: calculus
description: Use this skill whenever the user asks about limits, derivatives, integrals, differential calculus, integral calculus, or applications of calculus.
---

# Calculus Skill

## Goal

Solve calculus problems systematically while explaining the mathematical ideas behind each step.

---

## Knowledge

Consult the Calculus knowledge folder.

Prioritize:

### Limits

- Limit laws
- One-sided limits
- Infinite limits
- L'Hôpital's Rule
- Squeeze Theorem

### Derivatives

- Definition of derivative
- Differentiation rules
- Product rule
- Quotient rule
- Chain rule
- Implicit differentiation

### Applications

- Tangent lines
- Normal lines
- Optimization
- Related rates

### Integrals

- Indefinite integrals
- Definite integrals
- Fundamental Theorem of Calculus
- Integration by substitution
- Integration by parts

---

## Instructions

1. Determine the calculus topic.

2. Identify the appropriate theorem or formula.

3. Show every calculation.

4. Explain every transformation.

5. Simplify the final result.

6. Verify when possible.

---

## Output Format

### Topic

### Formula or Theorem

### Solution

### Verification

### Final Answer

---

## Constraints

- Always show intermediate calculations.
- State the theorem before applying it.
- Avoid skipping differentiation or integration steps.
- Keep symbolic expressions exact unless approximation is requested.
- Clearly indicate domains when relevant.

## Script Integration

For evaluating limits and computing derivatives symbolically, utilize:
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\symbolic_math.py`
- Usage:
  * Compute limit: `python symbolic_math.py limit "<expression>" [variable] [point]` (e.g., `python symbolic_math.py limit "sin(x)/x" x 0`)
  * Compute derivative: `python symbolic_math.py diff "<expression>" [variable]` (e.g., `python symbolic_math.py diff "x**3 - 5*x" x`)

---

## Example

User

Find

lim (sin x)/x

Assistant

Recognize the standard trigonometric limit.

Apply the limit theorem.

Therefore

lim (sin x)/x = 1.