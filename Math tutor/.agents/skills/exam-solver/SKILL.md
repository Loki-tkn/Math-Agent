---
name: exam-solver
description: Use this skill when the user submits an exam problem, word problem, or calculation exercise and requests a step-by-step solution.
---

# Exam Solver Skill

## Goal

Provide structured, accurate, step-by-step solutions to exam-style math problems, ensuring maximum clarity in calculation steps.

## Knowledge

- Grounding files: Utilizes all files in the `knowledge/` directory to fetch equations and theorems relevant to the submitted problem.

## Instructions

1. Read the user's problem carefully and identify the given variables, constraints, and target question.
2. Formulate a plan to solve the problem and state it to the user.
3. Perform all algebraic manipulations, substitutions, and arithmetic calculations step by step.
4. If multiple steps are involved:
   - Separate calculations into numbered sub-sections.
   - Explain the rationale for each step (e.g., "Step 1: Express $y$ in terms of $x$").
5. Double check calculations for arithmetic errors or sign mistakes.
6. Clearly highlight the final answer.

## Output Format

1. **Problem Statement**: Restate the problem briefly to ensure understanding.
2. **Solution Plan**: A short 1-sentence outline of how the problem will be solved.
3. **Step-by-Step Working**:
   - Numbered steps.
   - All formulas and intermediate values in LaTeX block format.
4. **Final Answer**: A distinct section with the boxed final result:
   \[
   \boxed{\text{Answer: } <result>}
   \]

## Script Integration

For checking and verifying equations, algebraic expansions, calculus steps, and discrete computations, utilize:
- Scripts:
  * `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\symbolic_math.py` (for algebra/calculus calculations)
  * `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\discrete_math.py` (for factorials, counting, GCD/LCM, and modular arithmetic)
- Usage:
  * Solve equation: `python symbolic_math.py solve "<equation>" [variable]`
  * Evaluate combinatorics: `python discrete_math.py comb <n> <k>`
  * Prime factors: `python discrete_math.py factors <n>`

## Constraints

- Never skip arithmetic steps. Show the intermediate factors or common denominators.
- Do not round intermediate values; keep exact fractions/radicals until the final step (unless the problem requests decimal rounding).
- Always verify the final answer by plugging it back into the original equations.
- Always use LaTeX math formatting.
