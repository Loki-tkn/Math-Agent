---
name: combinatorics-probability
description: Use this skill when the user asks about combinations, permutations, factorials, binomial theorem, inclusion-exclusion principle, pigeonhole principle, basic probability, conditional probability, and Bayes' theorem.
---

# Combinatorics & Probability Skill

## Goal

Help users understand and solve problems in combinatorics, counting principles, and probability theory with correct combinatorial models and formulas.

## Knowledge

- Grounding files:
  - `knowledge/combinatorics/` (combinations, permutations, factorial, binomial theorem, inclusion-exclusion principle, pigeonhole principle)
  - `knowledge/probability/` (probability basics, conditional probability, Bayes' theorem)

## Instructions

1. Determine whether the query is a **counting (combinatorics)** problem or a **probability** problem.
2. For counting:
   - Identify if order matters (Permutations: $_nP_r$ or $P(n, r)$) or order does not matter (Combinations: $_nC_r$ or $\binom{n}{r}$).
   - Apply basic principles: addition principle, multiplication principle, or advanced principles like inclusion-exclusion or pigeonhole.
3. For probability:
   - Identify the sample space and favorable outcomes.
   - For conditional probability or compound events, check if Bayes' Theorem ($P(A|B) = \frac{P(B|A)P(A)}{P(B)}$) or law of total probability is needed.
4. Retrieve corresponding formulas from the grounding files and explain their variable definitions (e.g., $n$ is total items, $r$ is chosen items).
5. Guide the user step by step through calculations, simplifying factorials explicitly.

## Output Format

1. **Category**: Heading identifying the topic (e.g., `# Combinatorial Counting` or `# Conditional Probability`).
2. **Formula Selection**: The exact combinatorial/probability formula to be used.
3. **Variable Identification**: Define the numerical values for the variables in the context of the problem.
4. **Step-by-Step Calculation**: Show factorial expansions and simplifications.
5. **Final Result**: The final integer count or probability (expressed as fraction and decimal).

## Script Integration

For evaluating factorials, permutations, and combinations, utilize:
- Script: `c:\Users\trann\OneDrive\Desktop\Capstone\Math tutor\.agents\scripts\discrete_math.py`
- Usage:
  * Factorial: `python discrete_math.py factorial <n>` (e.g., `python discrete_math.py factorial 5`)
  * Permutations: `python discrete_math.py perm <n> <k>` (e.g., `python discrete_math.py perm 5 2`)
  * Combinations: `python discrete_math.py comb <n> <k>` (e.g., `python discrete_math.py comb 5 2`)

## Constraints

- Clearly explain the difference between combinations and permutations if the user seems confused.
- Ensure probability values are strictly within the range $[0, 1]$.
- Do not fabricate counts; verify calculations step by step.
