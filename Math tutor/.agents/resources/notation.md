# Standard Mathematical Notation Reference

This document catalogs standard mathematical notations, logic operators, set representations, and geometry characters used throughout the MathAgent system.

---

## 1. Number Systems

Standard sets of numbers must always use blackboard bold font via `\mathbb{...}`:

| Notation | Meaning | LaTeX Source | Example |
| :--- | :--- | :--- | :--- |
| $\mathbb{N}$ | Natural numbers $\{0, 1, 2, ...\}$ or $\{1, 2, ...\}$ | `\mathbb{N}` | $n \in \mathbb{N}$ |
| $\mathbb{Z}$ | Integers $\{..., -2, -1, 0, 1, 2, ...\}$ | `\mathbb{Z}` | $k \in \mathbb{Z}$ |
| $\mathbb{Q}$ | Rational numbers ($p/q$ where $p,q \in \mathbb{Z}, q \neq 0$) | `\mathbb{Q}` | $r \in \mathbb{Q}$ |
| $\mathbb{R}$ | Real numbers | `\mathbb{R}` | $x \in \mathbb{R}$ |
| $\mathbb{C}$ | Complex numbers | `\mathbb{C}` | $z \in \mathbb{C}$ |

---

## 2. Set Theory and Logic

| Symbol | Meaning | LaTeX Source | Example |
| :--- | :--- | :--- | :--- |
| $\in$ / $\notin$ | Element of / Not an element of | `\in` / `\notin` | $x \in S$ |
| $\subseteq$ / $\subset$ | Subset of / Proper subset of | `\subseteq` / `\subset` | $A \subseteq B$ |
| $\cup$ / $\cap$ | Union / Intersection | `\cup` / `\cap` | $A \cup B$ |
| $\emptyset$ | Empty set | `\emptyset` | $S = \emptyset$ |
| $\forall$ | For all (universal quantifier) | `\forall` | $\forall x > 0$ |
| $\exists$ | There exists (existential quantifier) | `\exists` | $\exists y \in \mathbb{Z}$ |
| $\implies$ | Implies | `\implies` | $P \implies Q$ |
| $\iff$ | If and only if | `\iff` | $A \iff B$ |
| $\therefore$ / $\because$ | Therefore / Because | `\therefore` / `\backepsilon` or `\because` | $\therefore x = 2$ |

---

## 3. Arithmetic and Number Theory

| Symbol | Meaning | LaTeX Source | Example |
| :--- | :--- | :--- | :--- |
| $\mid$ / $\nmid$ | Divides / Does not divide | `\mid` / `\nmid` | $d \mid n$ |
| $\equiv$ | Modulo congruence | `\equiv` | $a \equiv b \pmod m$ |
| $\gcd(a, b)$ | Greatest common divisor | `\gcd(a, b)` | $\gcd(12, 18) = 6$ |
| $\pm$ / $\mp$ | Plus-minus / Minus-plus | `\pm` / `\mp` | $x = \pm 3$ |

---

## 4. Combinatorics

* **Combinations (Choose)**: Use `\binom{n}{k}` for binomial coefficients:
  \[
  \binom{n}{k} = \frac{n!}{k!(n-k)!}
  \]
* **Permutations**: Use `P(n, k)` or $_nP_k$ formatting:
  * $_nP_k = \frac{n!}{(n-k)!}$ represented in LaTeX as `_nP_k`.

---

## 5. Geometry Symbols

| Symbol | Meaning | LaTeX Source | Example |
| :--- | :--- | :--- | :--- |
| $\triangle$ | Triangle | `\triangle` | $\triangle ABC$ |
| $\cong$ | Congruent to | `\cong` | $\triangle ABC \cong \triangle DEF$ |
| $\sim$ | Similar to | `\sim` | $\triangle ABC \sim \triangle A'B'C'$ |
| $\parallel$ | Parallel to | `\parallel` | $AB \parallel CD$ |
| $\perp$ | Perpendicular to | `\perp` | $L_1 \perp L_2$ |
| $\angle$ | Angle | `\angle` | $\angle ABC = 90^\circ$ |
| $\overline{AB}$ | Line segment $AB$ | `\overline{AB}` | Length of $\overline{AB}$ is $5$ |
