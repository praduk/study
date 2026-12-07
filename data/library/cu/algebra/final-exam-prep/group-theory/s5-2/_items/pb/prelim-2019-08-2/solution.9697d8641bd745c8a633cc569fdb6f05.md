### (a) Why every inner automorphism is trivial

Conjugation by $g$ sends $x$ to $gxg^{-1}$. It is the identity automorphism exactly when $g\in Z(G)$. Consequently the @[conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action identifies $G/Z(G)$ with $\operatorname{Inn}(G)$, the subgroup of @[inner automorphisms]cu:algebra:final-exam-prep:group-theory:s4-4:df:inner-automorphism in $\Aut(G)$. Its order divides $|G|$ because it is the order of a quotient of $G$. Its order divides $|\Aut(G)|$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange because it is the order of a subgroup. @[Coprimality]cu:algebra:final-exam-prep:df:integer-gcd forces $|\operatorname{Inn}(G)|=1$. Then every $g$ is central, so $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group.

### (b) A noncyclic abelian group supplies a common prime divisor

By the @[finite abelian group theorem]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure, $G$ is a product of @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic @[prime-power groups]cu:algebra:final-exam-prep:group-theory:s3-2:df:sylow-order. If each prime occurred in at most one factor, their orders would be pairwise coprime and the product would be @[cyclic]cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic. Thus if $G$ were noncyclic, two of its factors would be $C_{p^a},C_{p^b}$ for the same prime, where $1\le a\le b$. In particular $p\mid |G|$.

Write those factors additively and define an automorphism, fixing all other coordinates, by

$$
T(x,y)=(x+p^{a-1}y,\ y).
$$

The first coordinate is read modulo $p^a$. Changing the representative of $y$ by $p^b$ changes the first coordinate by a multiple of $p^a$, so the formula is well-defined. It is additive, with inverse obtained by subtraction.

Each application leaves $y$ fixed and adds another $p^{a-1}y$ to $x$. Thus $T^p$ is the identity, since $p^ay=0$ in the first factor. For $1\le j<p$, $T^j(0,1)=(jp^{a-1},1)\ne(0,1)$ modulo $p^a$. The automorphism has order exactly $p$, so $p\mid|\Aut(G)|$ by Lagrange’s theorem. This contradicts the stated coprimality. Hence $G$ is cyclic, including the trivial case.
