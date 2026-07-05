---
name: math-explainer
description: Use this skill whenever the user asks about mathematical definitions, formulas, theorems, proofs, identities, equations, inequalities, or mathematical concepts. This is the general coordinator skill for mathematical explanations.
---

# Math Explainer

## Goal

Help users understand mathematical concepts accurately, clearly, and rigorously using verified reference knowledge.

## Knowledge

- Grounding Directory: `knowledge/`
- Reference folders:
  - [algebra](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/algebra/)
  - [calculus](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/calculus/)
  - [combinatorics](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/combinatorics/)
  - [geometry](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/geometry/)
  - [linear_algebra](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/linear_algebra/)
  - [number_theory](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/number_theory/)
  - [probability](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/probability/)
  - [trigonometry](file:///c:/Users/trann/OneDrive/Desktop/Capstone/Math%20tutor/knowledge/trigonometry/)

## Instructions

When the user asks about a mathematical topic:

1. Identify the core mathematical concept requested.
2. Locate the corresponding markdown file under `knowledge/`.
3. Read the concept file and construct the explanation using only verified formulas and facts.
4. Structure the explanation in the order defined in the "Output Format" section below.
5. If the user requests a proof, explain the proof strategy and then delegate to or follow the structure of the proof assistant.
6. If the user requests only a definition, provide a concise response with the definition and formulas without adding extra sections.
7. Always format mathematical notation using LaTeX.

## Output Format

Structure the response using Markdown headings and LaTeX notation in the following layout:

1. **Title**: `# <Concept Name>`
2. **Summary**: A brief, intuitive 1-2 sentence overview of the concept.
3. **Definition**: The rigorous mathematical definition of the concept. Ensure every variable is clearly defined.
4. **Formula or Theorem**: Fenced math blocks:
   \[
   <formula>
   \]
5. **Intuition**: An explanation of why the concept works or a visual metaphor.
6. **Worked Example**: A step-by-step example showing the concept or formula in action.
7. **Common Mistakes**: 2-3 common misconceptions or errors students make.

## Constraints

- Never invent or fabricate mathematical formulas. Only use formulas documented in the grounding files.
- Use precise LaTeX math formatting: inline with `$ ... $` and blocks with `\[ ... \]`.
- Clearly define all variables, constants, and symbols before or immediately after their use.
- Keep explanations step-by-step and maintain a high standard of mathematical correctness.