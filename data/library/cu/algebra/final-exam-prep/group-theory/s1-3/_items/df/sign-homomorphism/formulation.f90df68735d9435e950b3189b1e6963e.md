Let $\sgn:S_n \to \set{-1, 1}$ map to 1 if the permutation is even and -1 if the permutation is odd.  This is equivalent to the determinant of the corresponding permutation matrix.

Every permutation $\sigma \in S_n$ can be expressed as a product of transpositions:
$$\sigma = \tau_1 \tau_2 \cdots \tau_k$$.

While this decomposition is not unique, the parity (evenness or oddness) of the number of transpositions $k$ is always invariant for a given $\sigma$.

* **Even Permutation:** A permutation $\sigma$ is **even** if it can be written as a product of an even number of transpositions ($k$ is even). Its sign is $\operatorname{sgn}(\sigma) = +1$.
* **Odd Permutation:** A permutation $\sigma$ is **odd** if it can be written as a product of an odd number of transpositions ($k$ is odd). Its sign is $\operatorname{sgn}(\sigma) = -1$.

For a single cycle of length $m$, $(a_1 \; a_2 \; \dots \; a_m)$, it can be decomposed into $m - 1$ transpositions:
$$(a_1 \; a_2 \; \dots \; a_m) = (a_1 \; a_m)(a_1 \; a_{m-1}) \cdots (a_1 \; a_2)$$
Therefore, a cycle of **odd length** is an **even permutation**, and a cycle of **even length** is an **odd permutation**.
