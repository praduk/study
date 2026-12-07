Here is a quotient proof independent of the @[cyclic-rotation proof]cu:algebra:final-exam-prep:group-theory:s3-2:th:cauchy. @[Induct on]cu:algebra:final-exam-prep:th:induction $|G|$ and take $x\ne1$. If $p\mid |x|$, the element $x^{|x|/p}$ has order $p$.

Otherwise $C=\langle x\rangle$ is normal by @[commutativity]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group and $p\mid |G/C|$. This quotient is smaller and abelian, so take $yC$ of order $p$ there.

Since $(yC)^{|y|}=C$, @[divisibility of periods]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents gives $p\mid |y|$. Then $y^{|y|/p}$ has order $p$. The smallest possible case $|G|=p$ falls under the first branch @[by Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

**Uses** · @[orders of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders · @[the quotient group law]cu:algebra:final-exam-prep:group-theory:s3-1:th:quotient-law · @[induction]cu:algebra:final-exam-prep:th:induction · @[prime divisibility]cu:algebra:final-exam-prep:th:prime-factorization
