**Strategy.** Connect the cyclic quotient by the center with the inner automorphism group. Then construct an involution to test the proposed possibilities for the full automorphism group.

1. **Lift a central-quotient generator.** **(a)** Let $aZ(G)$ generate the quotient. Every element has the form $a^i z$ with $z$ in the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center. Such elements commute because the central factors commute with everything and powers of $a$ commute with one another.

2. **Apply this to inner automorphisms.** **(b)** @[Conjugation]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action identifies $G/Z(G)$ with the subgroup of inner automorphisms. Every @[subgroup of a cyclic group is cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups, so (a) applies.

3. **Find an involution.** **(c)** Inversion is a homomorphism for abelian $G$ and its square is the identity. If some element differs from its inverse, inversion has order two. Otherwise $G$ is @[a vector space over]cu:algebra:final-exam-prep:group-theory:s4-4:df:elementary-abelian $\F_2$. As it has more than two elements, its basis has at least two members. Exchanging two basis members yields the @[order-two automorphism]cu:algebra:final-exam-prep:group-theory:s4-4:rk:two-element-basis. This also treats infinite $G$ under the usual choice convention.

4. **Combine the implications.** **(d)** If $\Aut(G)$ were cyclic, (b) would give abelian $G$. Part (c) would give an element of order two in the finite odd-order group $\Aut(G)$, contrary to @[Lagrange's theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.
