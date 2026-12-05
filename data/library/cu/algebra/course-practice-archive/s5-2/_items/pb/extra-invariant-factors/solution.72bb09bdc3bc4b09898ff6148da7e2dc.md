Use @[the finite abelian group decomposition]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure. For three small cases the lists (largest factor first) are these.

- $270=2\cdot3^3\cdot5$ gives $(270),(90,3),(30,3,3)$.
- $320=2^6\cdot5$ gives all partitions $(e_1,\ldots,e_t)$ of 6 in decreasing order, taking $(5\cdot2^{e_1},2^{e_2},\ldots,2^{e_t})$. The partitions are $6;51;42;411;33;321;3111;222;2211;21111;111111$, written as strings of parts.
- $105=3\cdot5\cdot7$ gives $(105)$.

For $9801=3^4\,11^2$, take each of $E=(4),(3,1),(2,2),(2,1,1),(1,1,1,1)$ and $F=(2),(1,1)$. Pad with zeros on the right and form $(3^{E_j}11^{F_j})_j$, discarding ones. This gives exactly ten lists. For $44100=2^2 3^2 5^2 7^2$, independently choose for each $p=2,3,5,7$ whether to split its square. For any subset $S$ of these primes let $b=\prod_{p\in S}p$. The corresponding list is $(44100/b,b)$, dropping $b=1$. These are the sixteen possibilities.

**Sources** · @[elementary divisors and invariant factors]cu:algebra:final-exam-prep:group-theory:s5-2:df:abelian-invariants.
