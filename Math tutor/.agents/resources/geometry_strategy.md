# Geometry Proof and Problem-Solving Strategies

Solving geometry problems requires finding connections between angles, lengths, areas, and collinearity. This document outlines general approaches and analytical methods.

---

## 1. Synthetic Geometry Strategies

### A. Angle Chasing
The process of calculating and comparing angles across a configuration:
1. **Inscribed Angles**: For a circle, angles subtended by the same arc are equal.
2. **Cyclic Quadrilaterals**: Identify cyclic quadrilaterals by checking if:
   * Opposite angles sum to $180^\circ$ ($\angle A + \angle C = 180^\circ$).
   * Two vertices see a line segment connecting the other two under the same angle ($\angle DAC = \angle DBC$).
   * External angle equals opposite interior angle.
3. Once a quadrilateral is proven cyclic, immediately check for new angle equalities.

### B. Similarity and Concurrency
* **Similar Triangles ($\sim$)**: Look for shared angles (AA criterion) to establish similarity, then set up equal ratios of sides:
  \[
  \frac{AB}{DE} = \frac{BC}{EF} = \frac{CA}{FD}
  \]
* **Ceva's Theorem**: Prove concurrency of lines $AD, BE, CF$ inside $\triangle ABC$ by checking:
  \[
  \frac{AF}{FB} \cdot \frac{BD}{DC} \cdot \frac{CE}{EA} = 1
  \]
* **Menelaus's Theorem**: Prove collinearity of points $D, E, F$ on the sides of $\triangle ABC$ by checking:
  \[
  \frac{AF}{FB} \cdot \frac{BD}{DC} \cdot \frac{CE}{EA} = 1
  \]
  *(Note: For Menelaus, the points lie on extension lines rather than all on interior segments.)*

### C. Power of a Point & Radical Axis
* **Power of a Point**: For a point $P$ and a circle with secants/tangents through $P$:
  * Intersecting chords: $PA \cdot PB = PC \cdot PD$.
  * Tangent-secant: $PT^2 = PA \cdot PB$.
* **Radical Axis**: The locus of points with equal power with respect to two circles. It is a straight line.
  * For three circles, the three pairwise radical axes are either parallel or meet at a single point (the **radical center**). This is a primary tool to prove three lines are concurrent.

---

## 2. Analytical Geometry Strategies

When synthetic proofs are elusive, geometric problems can be solved algebraically using coordinates:

* **Cartesian Coordinates**: Place the origin $(0,0)$ at a convenient vertex or center (e.g. right angle of a right triangle) and assign $(x, y)$ coordinates to all points.
* **Complex Coordinates**: Represent points as complex numbers $a, b, c \in \mathbb{C}$ on the complex plane. Extremely powerful for rotations, reflections, and circle geometry (using the unit circle where $z\bar{z} = 1$).
* **Barycentric Coordinates**: Define the position of a point $P$ relative to a reference triangle $ABC$ using masses $(u, v, w)$ such that $u\vec{A} + v\vec{B} + w\vec{C} = (u+v+w)\vec{P}$. Outstanding for proving concurrency and collinearity.
