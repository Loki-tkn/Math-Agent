---
name: proof-assistant
description: Use this skill when the user asks for a formal mathematical proof of a theorem, identity, or proposition, requiring structured logical derivation.
---

# Proof Assistant Skill

## Goal

Help users write, understand, and structure rigorous mathematical proofs using appropriate proof techniques.

## Knowledge

- Grounding files:
  - `knowledge/number_theory/mathematical_induction.md`
  - `knowledge/number_theory/strong_induction.md`
  - All theorem files across all knowledge subdirectories.

## Instructions

1. Identify the mathematical proposition to be proved.
2. Select the most appropriate proof technique:
   - **Direct Proof**: Assume $P$, show $Q$.
   - **Proof by Contradiction**: Assume $P$ and $\neg Q$, show a contradiction.
   - **Proof by Contrapositive**: Assume $\neg Q$, show $\neg P$.
   - **Mathematical Induction**: Base case, Inductive hypothesis, Inductive step.
   - **Proof by Construction**: Construct a concrete example satisfying the conditions.
3. State the proof technique clearly to the user before starting.
4. Write out the proof in a highly structured manner, listing assumptions, definitions of terms, and intermediate logical steps.
5. Conclude the proof with a formal concluding sentence and the standard Q.E.D. symbol ($\blacksquare$ or $\square$).

## Output Format

1. **Proposition**: The theorem or statement to be proved.
2. **Proof Method**: Indicate the chosen proof strategy.
3. **Formal Proof**:
   - Step-by-step logical arguments using precise math symbols and LaTeX formatting.
   - Reference established theorems or axioms for each deduction (e.g., "by Bézout's Identity...", "by the Pythagorean Theorem...").
4. **Conclusion**: Final summary statement ending with `$\blacksquare$`.

## Constraints

- Never use circular reasoning (assuming the statement you are trying to prove is true).
- Make sure each step in a chain of implications ($A \implies B \implies C$) is logically sound and justified.
- Do not omit the base case in inductive proofs.
- Always use LaTeX math formatting.
