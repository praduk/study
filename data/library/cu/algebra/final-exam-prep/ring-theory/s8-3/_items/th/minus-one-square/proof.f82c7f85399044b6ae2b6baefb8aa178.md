**Check necessity.** For $p=2$ take $x=1$. For odd $p$, a solution has @[order four]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents, so $4\mid p-1$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

**Pair inverses modulo the prime.** Conversely, @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group the nonzero residues into inverse pairs. Only $1,-1$ are self-inverse by $(x-1)(x+1)=0$ in the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field of residues modulo $p$ (@[Bézout’s identity]cu:algebra:final-exam-prep:th:integer-bezout gives each nonzero residue an inverse).

Hence $(p-1)!\equiv-1\pmod p$. Pairing the same residues as $k,p-k$ gives $(p-1)!\equiv(-1)^{(p-1)/2}(((p-1)/2)!)^2$. If $4\mid p-1$ the sign is positive, yielding a square root. This calculation uses no choice of a generator of the multiplicative group.
