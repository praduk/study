### (a) The Sylow subgroup of order eleven

Since $385=5\cdot7\cdot11$, the @[Sylow counting theorem]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow requires $n_{11}$ to divide $35$ and to be congruent to one modulo $11$. The divisors $1,5,7,35$ have residues $1,5,7,2$, respectively. Hence $n_{11}=1$. Conjugating the unique subgroup of order eleven gives another of that order, so it must give the original subgroup. This proves @[normality]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal.

### (b) The Sylow subgroup of order seven

This time $n_7$ divides $55$ and is one modulo $7$. The divisors $1,5,11,55$ have residues $1,5,4,6$, respectively. Thus we again have uniqueness. Write $P$ for this @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality of order seven.

Normality means that conjugation preserves $P$ as a set. To prove that it fixes every member of $P$, consider the @[conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action

$$
\varphi:G\longrightarrow\Aut(P),\qquad
\varphi(g)(x)=gxg^{-1}.
$$

A @[prime-order group is cyclic]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group, and an @[automorphism of a cyclic group]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut is determined by the image of a generator. Here any of the six nonidentity elements can be that image, so $|\Aut(P)|=6$. The order of $\varphi(G)$ divides $6$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange and divides $385$ by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. Since $\gcd(6,385)=1$, $\varphi(G)$ is trivial. Consequently $gxg^{-1}=x$ for all $g\in G$ and $x\in P$. This is exactly $P\le Z(G)$ by the definition of the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center.
