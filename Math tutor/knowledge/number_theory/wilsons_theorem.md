---
title: Wilson's Theorem
aliases:
  - Wilson Theorem
category: Number Theory
difficulty: Olympiad
keywords:
  - prime
  - factorial
  - congruence
related:
  - fermats_little_theorem
---
# Wilson's Theorem

## Summary

Wilson's Theorem provides a necessary and sufficient condition for determining whether a positive integer is prime using factorials.

---

# Statement

An integer

\[
p>1
\]

is prime if and only if

\[
\boxed{
(p-1)!
\equiv
-1
\pmod p
}
\]

Equivalently,

\[
(p-1)!
\equiv
p-1
\pmod p.
\]

---

# Proof Idea

For every nonzero residue modulo a prime \(p\), each element has a unique multiplicative inverse.

The only self-inverse elements are

\[
1
\]

and

\[
p-1.
\]

Every other element pairs with its inverse, leaving

\[
(p-1)!
\equiv
1(p-1)
=
-1
\pmod p.
\]

---

# Example

Verify that

\[
7
\]

is prime.

\[
6!
=
720
\]

Since

\[
720
\equiv
6
\equiv
-1
\pmod7,
\]

Wilson's Theorem holds.

---

# Applications

- Proving primality
- Olympiad Number Theory
- Congruence proofs

---

# Limitations

Wilson's Theorem is computationally inefficient for testing large primes.

---

# Common Mistakes

- Applying the theorem to composite numbers.
- Forgetting that the theorem is an "if and only if" statement.

---

# Related Concepts

- Fermat's Little Theorem
- Euler's Theorem
- Modular Arithmetic