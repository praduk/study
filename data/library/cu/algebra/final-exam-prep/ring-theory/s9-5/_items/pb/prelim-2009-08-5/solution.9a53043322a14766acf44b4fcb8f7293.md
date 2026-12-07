### Find the automorphism that fixes the original coefficients

Multiply $f$ by the inverse of its @[leading coefficient]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree so that it is monic. This leaves the degrees of all its factors unchanged. On $\F_q$ consider $\sigma(c)=c^p$. It preserves products, and it preserves sums by the @[Frobenius identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers in characteristic $p$. If $a^p=b^p$, then $(a-b)^p=0$, so $a=b$ in the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. Thus $\sigma$ is @[injective]cu:algebra:final-exam-prep:df:injective-map, and since $\F_q$ is finite, it is @[bijective]cu:algebra:final-exam-prep:df:map-properties.

This @[automorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ring-automorphism fixes $1$ and addition, hence fixes every element of the @[prime field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subfields-extensions $\F_p$. Conversely, a fixed element satisfies $c^p-c=0$. By the @[root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound this degree-$p$ @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions has at most $p$ roots, all accounted for by $\F_p$. So the fixed elements are precisely $\F_p$.

### Multiply the distinct translates of one irreducible factor

Choose a monic @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element $g$ of $f$ in $\F_q[x]$. Apply $\sigma$ to its coefficients, leaving the variable $x$ alone. This @[coefficientwise automorphism]cu:algebra:final-exam-prep:ring-theory:s9-1:th:polynomial-coefficient-map preserves degrees and monicity. It preserves irreducibility since we could undo any factorization with $\sigma^{-1}$. Furthermore, applying it to $f=gh$ gives $f=\sigma(g)\sigma(h)$, since the coefficients of $f$ lie in $\F_p$.

Repeat this operation. Only finitely many monic polynomials of degree $\deg g$ exist over $\F_q$, so the sequence cycles back to $g$ by bijectivity. Let $H$ be the product of the distinct polynomials in this cycle, each taken once. They are distinct monic irreducible divisors of $f$, so their product divides $f$ by @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean. The map $\sigma$ permutes the factors of $H$, making every coefficient of $H$ fixed. Thus $H$ already belongs to $\F_p[x]$.

### Use irreducibility over the smaller field

Divide $f$ by $H$ in $\F_p[x]$. The quotient and remainder also give a division in $\F_q[x]$, where $H\mid f$. By @[uniqueness of the remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division, the remainder was zero. Since $f$ is irreducible in $\F_p[x]$ and $H$ is monic of positive degree, we must have $H=f$. We have now exhibited *all* monic irreducible factors of $f$ in $\F_q[x]$ as translates of $g$. Each has degree $\deg g$, and multiplying a factor by a nonzero scalar cannot change this degree.
