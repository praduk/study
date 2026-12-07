### (a) Use the descending chain to construct an inverse

Fix $0\ne a\in R$. Each multiple of $a^{j+1}$ is a multiple of $a^j$ because $ra^{j+1}=(ra)a^j$. Thus the @[principal ideals]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal form a descending chain

$$
(a)\supseteq(a^2)\supseteq(a^3)\supseteq\cdots.
$$

If every inclusion were strict, this chain would violate the @[descending chain condition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:descending-chain-condition. Choose $n\ge1$ with $(a^n)=(a^{n+1})$. Now $a^n\in(a^{n+1})$, so there is an $r\in R$ with $a^n=ra^{n+1}$. The element $a^n$ is nonzero because $a$ is nonzero and $R$ is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. We may therefore @[cancel]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite $a^n$ to get $1=ra$. Explicitly, $a^n(1-ra)=0$, so the other factor must vanish in the domain. This constructs an inverse for every nonzero $a$, proving that $R$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field.

### (b) Pass the chain condition to a prime quotient

Let $P$ be any @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal. Its quotient $R/P$ is a domain by the @[prime ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests. It also satisfies DCC. Indeed, if @[ideals]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal in the quotient formed an infinite strictly descending chain, take their @[preimages]cu:algebra:final-exam-prep:df:maps-and-images under $R\to R/P$. These are ideals of $R$ by @[ideal correspondence]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-correspondence. Each inclusion remains strict: a class belonging to the larger ideal but missing from the smaller one has a representative in the larger preimage and outside the smaller. This would give a forbidden chain in $R$.

Part (a) now applies to $R/P$ and makes it a field. An ideal with field quotient is @[maximal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field, so $P$ is maximal.
