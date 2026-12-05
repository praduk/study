**Strategy.** Use coprimality to kill inner automorphisms. If an abelian primary component is noncyclic, build an automorphism whose prime order divides both orders.

1. **Kill the inner automorphisms.** (a) The @[inner automorphism group]cu:algebra:final-exam-prep:group-theory:s4-4:df:inner-automorphism is both a subgroup of $\Aut(G)$ and a quotient $G/Z(G)$ by @[the conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action. Its order divides both given orders by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, hence is one. Thus $G=Z(G)$.

2. **Locate two factors for the same prime.** (b) By @[the finitely generated abelian group theorem]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure a noncyclic finite abelian group must have two cyclic direct factors of orders $p^a,p^b$ for one prime $p$, with $1\le a\le b$: otherwise its prime-power factors all have coprime orders and their product is cyclic (@cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic). On these two factors define $T(x,y)=(x+p^{a-1}y,y)$, with the first coordinate taken modulo $p^a$.

3. **Verify the shear.** Replacing $y$ by $y+p^b$ changes the first coordinate by a multiple of $p^a$, so the map is well-defined. It is additive with inverse given by subtraction; fix all other factors.

4. **Compute its order.** Its $j$th power adds $jp^{a-1}y$, so $T$ has order exactly $p$ (test $y=1$). Then $p$ divides both orders, contradiction. The trivial group is cyclic as well.
