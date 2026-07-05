# LaTeX Mathematical Formatting Rules

This document establishes formatting guidelines for LaTeX math rendering to ensure absolute clarity, mathematical accuracy, and visual consistency across all explanations.

---

## 1. Inline vs. Display Formulas

* **Inline Math**: Used for small expressions, variables, or constants embedded directly within a text sentence.
  * *Delimiter*: Single dollar signs `$ ... $`.
  * *Example*: "Let $x$ be an integer such that $x \equiv 3 \pmod 5$."
* **Display/Block Math**: Used for primary equations, multi-line derivations, or major theorems that warrant a separate block line.
  * *Delimiter*: Brackets with slashes `\[ ... \]`.
  * *Example*:
    \[
    f(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
    \]
  * *Note*: Avoid using double dollar signs `$$ ... $$` as they are deprecated in some modern markdown renderers.

---

## 2. Standard Mathematical Functions

Never write functions in plain italics (e.g., *sin* or *log*). Always use the standard LaTeX backslash operators so they render in upright Roman font:

| Incorrect | Correct | LaTeX Source |
| :--- | :--- | :--- |
| $sin(x)$ | $\sin(x)$ | `\sin(x)` |
| $ln(x)$ | $\ln(x)$ | `\ln(x)` |
| $lim_{n \to \infty}$ | $\lim_{n \to \infty}$ | `\lim_{n \to \infty}` |
| $max(S)$ | $\max(S)$ | `\max(S)` |
| $gcd(a,b)$ | $\gcd(a,b)$ | `\gcd(a,b)` |

---

## 3. Delimiter Scaling (Brackets & Parentheses)

When wrapping fractions, matrices, or tall expressions, standard parentheses `( ... )` do not scale. You must use `\left` and `\right` to automatically resize the delimiters:

* **Incorrect**:
  \[
  (\frac{x}{y})^2
  \]
* **Correct**:
  \[
  \left(\frac{x}{y}\right)^2
  \]
* **LaTeX Source**: `\left(\frac{x}{y}\right)^2`

---

## 4. Text Inside Math Blocks

To write normal text inside a math block, wrap the words in `\text{...}` to prevent them from being rendered as squeezed, italicized mathematical variables:

* **Incorrect**:
  \[
  x^2 \ge 0 for all x \in R
  \]
* **Correct**:
  \[
  x^2 \ge 0 \quad \text{for all } x \in \mathbb{R}
  \]
* **LaTeX Source**: `x^2 \ge 0 \quad \text{for all } x \in \mathbb{R}`

---

## 5. Highlighting Final Answers

Highlight primary theorems, definitions, or final numeric solutions using the `\boxed{...}` command:

* **Example**:
  \[
  \boxed{a^2 + b^2 = c^2}
  \]
* **LaTeX Source**: `\boxed{a^2 + b^2 = c^2}`

---

## 6. Systems of Equations and Alignment

For multi-line derivations or systems of equations, align equations at the equals sign (`=`) or relations using `aligned` and the alignment character `&`:

* **Example**:
  \[
  \begin{aligned}
  (a+b)^2 &= (a+b)(a+b) \\
  &= a^2 + ab + ba + b^2 \\
  &= a^2 + 2ab + b^2
  \end{aligned}
  \]
* **LaTeX Source**:
  ```latex
  \begin{aligned}
  (a+b)^2 &= (a+b)(a+b) \\
  &= a^2 + ab + ba + b^2 \\
  &= a^2 + 2ab + b^2
  \end{aligned}
  ```
