### Split a group of order $253$ into cyclic factors

Since $253=11\cdot23$, @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $n_{23}\mid11$ and $n_{23}\equiv1\pmod{23}$, so $n_{23}=1$. Let $P=\langle a\rangle$ be this normal subgroup, and let $H=\langle b\rangle$ have order eleven. Both groups are @[cyclic of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. Their coprime orders give $P\cap H=\{1\}$. The @[product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size yields $|PH|=253$, so $PH=G$. By the @[splitting theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split, the possible groups are exactly $C_{23}\rtimes C_{11}$ with the different actions compared up to isomorphism.

### Classify the actions and exhibit both groups

An @[automorphism of P]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut has the form $a\mapsto a^u$, $u\in\F_{23}^\times$. This unit group is @[cyclic]cu:algebra:final-exam-prep:group-theory:s5-2:th:early-finite-unit-cycle of order twenty-two. If $b$ acts trivially, the resulting direct product is $C_{253}$ by @[coprimality]cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic.

If $b$ acts nontrivially, its image in $\Aut(P)$ has order eleven, since its order divides the prime eleven. The cyclic target has @[exactly one subgroup of order eleven]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups. Any nontrivial action maps $b$ to a generator of that same subgroup. Changing $b$ to $b^j$ for $1\le j<11$ runs through the other generator choices, so these actions give just one isomorphism type.

For an explicit action choose $u=2$. Indeed $2^{11}=2048=23\cdot89+1$ and $2\ne1\pmod{23}$. The automorphism $a\mapsto a^2$ therefore has order eleven, so it defines a @[semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect with $bab^{-1}=a^2$. This group is nonabelian because $a^2\ne a$, distinguishing it from $C_{253}$. These two groups exhaust the classification.
