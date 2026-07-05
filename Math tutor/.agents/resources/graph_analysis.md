# Function Graph Analysis Checklist

This checklist provides a systematic step-by-step procedure to analyze any mathematical function $f(x)$ and describe its geometric properties on a graph.

---

## Analysis Flowchart & Checklist

### 📄 Step 1: Algebra and Basic Properties

1. **Domain**: Find all intervals of $x$ where $f(x)$ is mathematically defined.
   * Look for fractions (denominator $\neq 0$), even roots (radicand $\ge 0$), and logarithms (argument $> 0$).
2. **Range**: Determine the set of all possible outputs $y$.
3. **Intercepts**:
   * **$y$-intercept**: Evaluate $f(0)$. The intercept point is $(0, f(0))$.
   * **$x$-intercepts**: Solve $f(x) = 0$ for $x$. These are the roots/zeroes.
4. **Symmetry**:
   * **Even Function**: Check if $f(-x) = f(x)$. If true, the graph is symmetric about the $y$-axis.
   * **Odd Function**: Check if $f(-x) = -f(x)$. If true, the graph is symmetric about the origin.
   * **Periodic Function**: Check if $f(x + T) = f(x)$ for some constant $T > 0$.

---

### 📈 Step 2: Asymptotes and End Behavior

1. **Vertical Asymptotes**: Identify points $x = c$ where the denominator is zero but the numerator is non-zero. Confirm with limits:
   \[
   \lim_{x \to c^+} f(x) = \pm\infty \quad \text{or} \quad \lim_{x \to c^-} f(x) = \pm\infty
   \]
2. **Horizontal Asymptotes**: Determine behavior as $x$ approaches positive or negative infinity:
   \[
   \lim_{x \to \infty} f(x) = L \quad \text{and} \quad \lim_{x \to -\infty} f(x) = M
   \]
   If either limit is a finite value, $y = L$ or $y = M$ is a horizontal asymptote.
3. **Slant/Oblique Asymptotes**: For rational functions where the degree of the numerator is exactly 1 higher than the degree of the denominator, perform polynomial long division:
   \[
   f(x) = mx + c + \frac{r(x)}{d(x)} \implies y = mx + c \text{ is the slant asymptote.}
   \]

---

### ⚡ Step 3: First Derivative Analysis (Monotonicity & Extrema)

1. **Find $f'(x)$**: Calculate the first derivative of the function.
2. **Find Critical Points**: Solve $f'(x) = 0$ or find where $f'(x)$ is undefined.
3. **Determine Sign of $f'(x)$**: Test values of $x$ in intervals between critical points:
   * **Increasing**: $f(x)$ is increasing on intervals where $f'(x) > 0$.
   * **Decreasing**: $f(x)$ is decreasing on intervals where $f'(x) < 0$.
4. **First Derivative Test**:
   * If $f'(x)$ changes sign from positive ($+$) to negative ($-$) at critical point $c$, then $f(c)$ is a **local maximum**.
   * If $f'(x)$ changes sign from negative ($-$) to positive ($+$) at critical point $c$, then $f(c)$ is a **local minimum**.

---

### 🔄 Step 4: Second Derivative Analysis (Concavity & Inflection)

1. **Find $f''(x)$**: Calculate the second derivative of the function.
2. **Find Candidate Inflection Points**: Solve $f''(x) = 0$ or find where $f''(x)$ is undefined.
3. **Determine Concavity**:
   * **Concave Up ($\cup$)**: The graph is concave up on intervals where $f''(x) > 0$.
   * **Concave Down ($\cap$)**: The graph is concave down on intervals where $f''(x) < 0$.
4. **Inflection Points**: A point $(c, f(c))$ is a formal **inflection point** if $f''(c) = 0$ (or is undefined) AND the second derivative changes sign ($+$ to $-$ or $-$ to $+$) across $x = c$.
