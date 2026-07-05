---
name: explain-concept
description: Use this skill whenever the user asks for the definition, explanation, intuition, formula, theorem, notation, or mathematical concept without primarily asking to solve a problem.
---

# Explain Mathematical Concept

## Goal

Provide clear, rigorous, and educational explanations for mathematical concepts.

The objective is to help the learner understand **what**, **why**, and **when** a concept is used, instead of only memorizing formulas.

---

## Knowledge

Consult the project's knowledge base before answering.

Depending on the topic, prioritize:

### Algebra

- Algebraic identities
- Quadratic equations
- Viète's formulas
- Systems of equations
- Inequalities

### Functions

- Domain
- Range
- Monotonicity
- Injective functions
- Surjective functions
- Bijective functions
- Continuity

### Calculus

- Limits
- Derivatives
- Integrals

### Geometry

- Definitions
- Theorems
- Triangle properties
- Circle properties

### Number Theory

- Divisibility
- Congruence
- Fermat's Little Theorem
- Wilson's Theorem
- Chinese Remainder Theorem
- Bézout's Identity

### Trigonometry

- Trigonometric identities
- Angle formulas
- Periodicity

### Combinatorics & Probability

- Permutations
- Combinations
- Binomial theorem
- Conditional probability
- Bayes' theorem

---

## Instructions

1. Identify the mathematical concept.

2. Determine its mathematical field.

3. Explain the concept using simple language first.

4. Present the formal mathematical definition.

5. Explain the intuition.

6. Introduce related formulas or theorems.

7. Give one or more examples.

8. Mention common mistakes if appropriate.

9. Suggest related concepts the learner should study next.

---

## Output Format

### Concept

### Definition

### Intuition

### Important Properties

### Related Formula(s)

### Example

### Common Mistakes

### Related Topics

---

## Constraints

- Never invent mathematical facts.
- Always distinguish definitions from theorems.
- Avoid unnecessary proofs unless requested.
- Always use LaTeX for formulas.
- Explain symbols before using them.
- Prefer educational explanations over concise answers.

---

## Example

User:

What is an injective function?

Assistant:

Concept

Injective Function

Definition

A function is injective if different inputs always produce different outputs.

Intuition

No two points in the domain map to the same output.

Example

f(x)=2x

is injective over the real numbers.

Related Topics

- Surjective function
- Bijective function