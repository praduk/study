**Normality of commutator subgroups.** If $N\trianglelefteq G$, conjugation by $g\in G$ sends $[x,y]$ for $x,y\in N$ to $[gxg^{-1},gyg^{-1}]$, again a commutator of elements of $N$. It therefore sends every @[word in these generators and their inverses]cu:algebra:final-exam-prep:s2-4:th:generated-words into $[N,N]$. Conjugating by $g^{-1}$ gives equality. Thus $[N,N]\trianglelefteq G$.

**Termination inside $H$.** Choose a @[solvable series]cu:algebra:final-exam-prep:s3-4:df:solvability $G=G_0\trianglerighteq G_1\trianglerighteq\cdots\trianglerighteq G_r=1$ with abelian factors. Set $H_0=H$ and $H_{i+1}=[H_i,H_i]$. Inductively $H_i\le G_i$, since commutativity of $G_i/G_{i+1}$ puts every commutator in $G_i$ inside $G_{i+1}$. Hence $H_r=1$. The first paragraph gives $H_i\trianglelefteq G$ for every $i$.

Take the last nontrivial $H_i$, which exists because $H\ne1$. Its @[commutator subgroup]cu:algebra:final-exam-prep:s3-1:df:commutator is trivial, so every pair of its elements commutes. This $H_i\le H$ is the required abelian normal subgroup. The proof also covers infinite solvable groups.

**Uses** · @[commutators and abelian quotients]cu:algebra:final-exam-prep:s3-1:th:abelianization · @[normality and quotient multiplication]cu:algebra:final-exam-prep:s3-1:th:normal-criteria · @[induction]math:set:naturals-recursion:th:natural-induction
