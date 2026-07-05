# Number Theory Problem-Solving Strategies

Number theory focuses on properties of integers. Proving integer properties relies on modular reductions, prime decompositions, divisibility rules, and infinite descent.

---

## 1. Modular Arithmetic and Residues

### A. Modulo Selection (Parity & Small Moduli)
Reduce the complexity of Diophantine equations or integer powers by examining them modulo a small integer:
* **Modulo 2 (Parity)**: Determine if variables must be even or odd.
* **Modulo 3, 4, 8 (Quadratic Residues)**: Perfect squares have restricted congruences:
  * $x^2 \equiv 0, 1 \pmod 3$
  * $x^2 \equiv 0, 1 \pmod 4$
  * $x^2 \equiv 0, 1, 4 \pmod 8$
  * *Example*: The equation $a^2 + b^2 = 2027$ has no integer solutions. Since $2027 \equiv 3 \pmod 4$, and the sum of two squares can only be $0+0=0$, $0+1=1$, or $1+1=2 \pmod 4$, it is impossible to sum to $3 \pmod 4$.
* **Modulo 9 (Cubic Residues)**: Cubes are always $\equiv -1, 0, 1 \pmod 9$.

### B. Coprimality and Inverses
If $\gcd(a, m) = 1$, then $a$ has a modular inverse $a^{-1} \pmod m$.
* Use **Bezout's Identity**: There exist integers $x,y$ such that $ax + my = 1$.
* Use **Fermat's Little Theorem**: If $p$ is prime and $p \nmid a$, then $a^{p-1} \equiv 1 \pmod p$.

---

## 2. Factorization & Prime Valuation

### A. Difference of Squares and Factoring
Convert additive equations to multiplicative equations. If we can factor an equation as:
\[
X \cdot Y = C \quad (\text{where } C \text{ is a constant integer})
\]
We can solve it by listing all integer factor pairs of $C$ and solving the resulting linear systems.

### B. p-adic Valuation ($v_p$)
The valuation $v_p(n)$ is the exponent of the highest power of prime $p$ that divides $n$.
* Properties:
  * $v_p(ab) = v_p(a) + v_p(b)$
  * $v_p(a + b) \ge \min(v_p(a), v_p(b))$, with equality if $v_p(a) \neq v_p(b)$.
* Useful for exponent problems and factorial problems (via **Legendre's Formula** for $v_p(n!)$).

---

## 3. Advanced Methods

### A. Bounding
 Diophantine equations (e.g. $y^2 = x^3 + x$) can be bounded. Show that for large $x$, $y^2$ is trapped strictly between two consecutive perfect squares (e.g., $k^2 < y^2 < (k+1)^2$), meaning no integer solution can exist. This limits solutions to a small finite set of small integers.

### B. Infinite Descent
Prove that an equation has no positive integer solutions by showing:
1. If a solution $(x_0, y_0, z_0)$ exists, we can construct a strictly smaller positive integer solution $(x_1, y_1, z_1)$ (e.g., $x_1 < x_0$).
2. This creates an infinite decreasing sequence of positive integers: $x_0 > x_1 > x_2 > \dots$, which violates the **Well-Ordering Principle** (every non-empty set of positive integers has a least element).
