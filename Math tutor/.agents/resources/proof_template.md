# Mathematical Proof Templates

Use these templates to write rigorous, logically sound mathematical proofs. Every proof should declare its method and walk step-by-step through the logical chain.

---

## 1. Direct Proof Template

**Method**: Direct derivation from axioms and established theorems.

```markdown
### Theorem / Proposition
State the theorem or proposition to be proved clearly in LaTeX.

### Proof (Direct)
1. **Starting Assumptions**: Let [define variables and preconditions, e.g., $n$ be an odd integer]. By definition, we can write [e.g., $n = 2k + 1$ for some integer $k$].
2. **Logical Chain**:
   * Calculate/transform: [Show intermediate equation steps in display LaTeX]
   * Describe each transformation: [e.g., "expanding the terms...", "substituting $x$ with $y$..."]
3. **Conclusion**: Since [intermediate result], we conclude that [final result].
   
$\blacksquare$ (Q.E.D.)
```

---

## 2. Proof by Contradiction Template

**Method**: Assume the negation of the proposition and show it leads to a logical impossibility.

```markdown
### Theorem / Proposition
State the proposition $P \implies Q$ to be proved.

### Proof (Contradiction)
1. **Assumption for Contradiction**: Assume for the sake of contradiction that the proposition is false. That is, assume [P is true AND Q is false, e.g., $\sqrt{2}$ is rational].
2. **Initial Form**: Express the negation mathematically [e.g., $\sqrt{2} = \frac{a}{b}$ where $a, b \in \mathbb{Z}$ and $\gcd(a,b) = 1$].
3. **Derivation**:
   * Transform terms to arrive at a contradiction: [Show step-by-step math]
4. **Identify Contradiction**: Point out the logical conflict [e.g., "This contradicts the assumption that $\gcd(a,b) = 1$ because both $a$ and $b$ are even"].
5. **Conclusion**: Since our assumption leads to a contradiction, it must be false. Therefore, the original proposition is true.

$\blacksquare$
```

---

## 3. Proof by Mathematical Induction Template

**Method**: Prove a base case, assume the statement holds for $k$, and prove it holds for $k+1$.

```markdown
### Theorem / Proposition
State the proposition $P(n)$ for all integers $n \ge a$.

### Proof (Mathematical Induction)
1. **Base Case**: Let $n = a$.
   * Left-hand side (LHS) = [value]
   * Right-hand side (RHS) = [value]
   * Since LHS = RHS, the proposition holds for $n = a$.
2. **Inductive Hypothesis**: Assume the proposition holds for $n = k$ where $k \ge a$. That is, assume:
   \[
   P(k) \quad \text{is true.}
   \]
3. **Inductive Step**: Show that $P(k) \implies P(k+1)$.
   * Consider the case for $n = k+1$:
     \[
     \text{Expression for } P(k+1) = ...
     \]
   * Substitute the inductive hypothesis $P(k)$ into the expression:
     [Show step-by-step algebraic manipulation to derive $P(k+1)$]
4. **Inductive Conclusion**: Since the base case and the inductive step have been proved, by the Principle of Mathematical Induction, $P(n)$ is true for all integers $n \ge a$.

$\blacksquare$
```

---

## 4. Proof by Contrapositive Template

**Method**: To prove $P \implies Q$, instead prove the equivalent statement $\neg Q \implies \neg P$.

```markdown
### Theorem / Proposition
State the conditional statement $P \implies Q$ to be proved.

### Proof (Contrapositive)
1. **Statement of Contrapositive**: We will prove the contrapositive: if [Q is false], then [P is false] ($\neg Q \implies \neg P$).
2. **Starting Assumption**: Assume that [Q is false, i.e., $\neg Q$ holds].
3. **Derivation**:
   * Derive $\neg P$ directly: [Show calculations]
4. **Conclusion**: Since we have shown that $\neg Q \implies \neg P$, the original statement $P \implies Q$ is also true.

$\blacksquare$
```
