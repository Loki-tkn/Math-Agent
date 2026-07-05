# Olympiad Mathematics Strategy Guide

Olympiad problems are non-routine and require creative reasoning rather than direct algorithmic application. This guide outlines standard thinking paradigms used to attack these problems.

---

## 1. Tactical Toolset

### A. The Extremal Principle
Focus on the "extreme" elements in a configuration (e.g., the largest, smallest, closest, or boundary elements):
* **Example formulation**: "Let $x$ be the smallest variable in the set," or "Let $P$ be the point that minimizes the distance to line $L$."
* **Utility**: Extremal elements often have restricted behaviors (e.g., the smallest element cannot have any elements smaller than it, creating a contradiction if a reduction step is applied).

### B. Invariants and Monovariants
For problems involving operations, transformations, or games:
* **Invariant**: A quantity that remains completely constant under any valid operation (e.g., parity, sum modulo $m$, coloring properties).
* **Monovariant**: A quantity that changes in a single direction (strictly increases or decreases) with each step.
* **Usage**: If you need to prove a state $B$ cannot be reached from state $A$, show that they have different invariants, or that reaching $B$ violates a monovariant limit.

### C. Double Counting
Count a set of objects or relationships in two different ways:
* **Grid Counting**: Summing rows then columns vs. columns then rows.
* **Graph Counting**: Summing degrees of vertices vs. counting edges ($2|E| = \sum \deg(v)$).
* **Utility**: Since both counts calculate the exact same quantity, equating the two formulas yields a non-trivial identity or inequality.

---

## 2. General Problem-Solving Workflow

### 🔍 Phase 1: Exploration (Small Cases)
* **Action**: Do not try to solve the general case $n$ immediately. Evaluate the configuration for small values: $n = 1, 2, 3, 4$.
* **Goal**: Build visual intuition, observe recurring values, and formulate a **conjecture** (which can then be proved by induction).

### 💡 Phase 2: Symmetry and Simplification
* **Action**: Look for symmetric variables. If an inequality is symmetric with respect to variables $a, b, c$, you can assume an ordering without loss of generality (WLOG):
  \[
  a \le b \le c
  \]
* **Goal**: Restricts the search space and simplifies algebraic cases.

### 🎨 Phase 3: Grid and Coloring Arguments
* **Action**: In combinatorics, map the problem onto a grid or graph. Apply a coloring scheme (e.g., a two-color chessboard pattern or a three-color stripe pattern).
* **Goal**: Prove that specific coverings (such as covering a grid with dominoes) or paths are impossible based on the balance of colored cells.

### 🐦 Phase 4: Pigeonhole Principle (Dirichlet's Principle)
* **Action**: Define "pigeons" (items) and "pigeonholes" (categories).
* **Formula**: If $n$ items are distributed into $k$ pigeonholes, and $n > k$, then at least one pigeonhole must contain at least:
  \[
  \left\lceil \frac{n}{k} \right\rceil \text{ items.}
  \]
* **Goal**: Prove existence of a specific pair of items with a shared property (e.g., two numbers with a difference divisible by $m$).
