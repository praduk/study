**Strategy.** Apply the power map to the factors and use the orbit of a monic irreducible factor to recover the original polynomial.

**Find the fixed coefficients.** Scale $f$ to be monic. On $\F_q$ the map $c\mapsto c^p$ preserves sums by the binomial theorem in characteristic $p$ and products by commutativity. It is injective (a field has no nonzero nilpotents), hence bijective by finiteness. Its fixed coefficients are exactly $\F_p$: the $p$ prime-field elements are fixed because the map fixes $1$, and $T^p-T$ has at most $p$ roots by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

Applying this permutation to coefficients gives an automorphism $\sigma$ of $\F_q[x]$ preserving degrees and factorizations (@[the coefficientwise extension]cu:algebra:final-exam-prep:ring-theory:s9-1:th:polynomial-coefficient-map).

**Follow a factor through its orbit.** Choose any monic irreducible factor $g$ of $f$ in $\F_q[x]$. Each of $g,\sigma(g),\ldots$ is monic irreducible of the same degree and divides $\sigma(f)=f$. Multiply the **distinct** members of this finite orbit to obtain $h$. Distinct monic irreducibles are relatively prime, so $h\mid f$ by @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division and @[irreducibles are prime in a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-irreducible-prime. Its coefficients are fixed by $\sigma$ because $\sigma$ permutes its factors, hence $h\in\F_p[x]$.

Dividing $f$ by the monic $h$ in $\F_p[x]$ has the same zero remainder as in $\F_q[x]$ by uniqueness. Irreducibility over $\F_p$ forces $h=f$. Thus every factor has the degree of $g$.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Frobenius power identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers · @[Polynomial rings over a field are Euclidean]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean
