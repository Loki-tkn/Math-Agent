---
name: functions
description: Use this skill when the user asks about mathematical functions, functional properties (injectivity, surjectivity, bijectivity), composite functions, inverse functions, domain and range, or functional equations.
---

# Functions Skill

## Goal

Assist users in defining, analyzing, composing, and finding inverse properties of mathematical functions.

## Knowledge

- Grounding files:
  - `knowledge/algebra/functions/function_properties.md`
  - Relevant domain/range definitions in algebra and calculus folders.

## Instructions

1. Identify the query type:
   - Finding the domain and range of a function.
   - Proving or verifying functional properties (injective, surjective, bijective).
   - Composing functions (e.g., $f(g(x))$).
   - Finding inverse functions ($f^{-1}(x)$).
2. Retrieve relevant definitions from the knowledge base.
3. For finding the domain:
   - Check algebraic restrictions (denominators $\neq 0$, expressions under even roots $\ge 0$, logarithmic arguments $> 0$).
4. For proving injectivity:
   - Start with $f(a) = f(b)$ and prove that it implies $a = b$.
5. For finding the inverse:
   - Set $y = f(x)$, solve for $x$ in terms of $y$, and swap the variables. Check that the domain of the inverse matches the range of the original function.

## Output Format

1. **Functions Topic**: Title heading.
2. **Function Definition**: Define the domain, codomain, and rule of the function (e.g., $f: \mathbb{R} \to \mathbb{R}$ given by $f(x) = ...$).
3. **Step-by-Step Analysis**:
   - For domain/range: step-by-step inequalities.
   - For composition/inverse: step-by-step algebraic manipulation.
4. **Final Result**: The final simplified function expression, domain, or mapping properties.

## Script Integration

For finding functional compositions and solving inverse equations ($y = f(x)$ solved for $x$):
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\symbolic_math.py`
- Usage:
  * Solve inverse equation: `python symbolic_math.py solve "y - f(x)" x` (where $f(x)$ is the function expression)
  * Simplify composition expression: `python symbolic_math.py simplify "f(g(x))"` (e.g., `python symbolic_math.py simplify "2 * (x**2 + 1) + 3"`)

## Constraints

- Never state that an inverse exists without verifying that the function is bijective (or restricting the domain to make it bijective, e.g., for square root or trigonometric inverses).
- Use proper mathematical sets and intervals (e.g., $(-\infty, 0) \cup (0, \infty)$ or $\mathbb{R} \setminus \{0\}$).
- Always use LaTeX math formatting.
