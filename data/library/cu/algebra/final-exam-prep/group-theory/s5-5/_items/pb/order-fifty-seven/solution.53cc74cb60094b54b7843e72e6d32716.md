### Split off the subgroup of order nineteen

By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, the number of subgroups of order nineteen divides three and is one modulo nineteen. It must be one, so this subgroup $N=\langle a\rangle$ is normal. Let $H=\langle b\rangle$ be a Sylow subgroup of order three. Both groups are @[cyclic of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. Their intersection has order dividing the coprime numbers nineteen and three, so it is trivial. The @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size gives $|NH|=19\cdot3=57$, hence $NH=G$.

By the @[internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split, $G$ is determined by how $b$ conjugates $a$. Write $bab^{-1}=a^u$. Since conjugation is an @[automorphism of a cyclic group]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut, $u$ is a nonzero residue modulo nineteen. Conjugating three times gives $a^{u^3}=a$, since $b^3=1$. Thus $u^3\equiv1\pmod{19}$. Conversely, each such $u$ defines an action of $C_3$, hence a group of order $57$ by the @[semidirect product construction]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect.

### Which actions yield different groups?

Modulo nineteen, $7^2=49\equiv11$ and $7^3\equiv77\equiv1$. Thus $1,7,11$ are three distinct roots of $t^3-1$. They are all the roots: modulo nineteen the polynomial factors as $(t-1)(t-7)(t-11)$, and a field has no zero divisors.

For $u=1$ the two generators commute, giving $C_{19}\times C_3\cong C_{57}$ by @[coprimality of the orders]cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic. For $u=7$ changing the generator of $H$ from $b$ to $b^2$ changes the exponent from $7$ to $7^2\equiv11$. These two actions therefore describe the same isomorphism type. It is nonabelian because $a^7\ne a$. We obtain exactly two groups: $C_{57}$ and $C_{19}\rtimes C_3$ with $bab^{-1}=a^7$.
