### The abelian groups

Write $C_m$ for the @[cyclic group]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic of order $m$. The @[finite abelian group theorem]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure expresses a finite @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group $2$-group as a product of cyclic groups of orders $2^{a_i}$, with positive exponents. At order $2^3$ the exponents must sum to three. The possibilities $3$, $2+1$ and $1+1+1$ give

$$
C_8,\qquad C_4\times C_2,\qquad C_2\times C_2\times C_2.
$$

Their largest @[element orders]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order are $8,4,2$, respectively, since the @[order of a tuple]cu:algebra:final-exam-prep:group-theory:s5-1:th:coordinates is the @[least common multiple]cu:algebra:final-exam-prep:th:gcd-lcm-exponents of its coordinate orders. They are therefore pairwise nonisomorphic.

### In a nonabelian group the action on a four-element subgroup is forced

Now suppose $G$ is nonabelian. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange its possible element orders are $1,2,4,8$. An element of order eight would generate $G$ and make it abelian. If every element had square one, then $xy=(xy)^{-1}=y^{-1}x^{-1}=yx$ for all $x,y$, again making $G$ abelian. Hence some $r$ has order four.

Let $R=\langle r\rangle$ and choose $s\notin R$. Then $R$ has @[index two and is normal]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two, so its two right cosets are $R$ and $Rs$. The latter contains the four different elements $s,rs,r^2s,r^3s$ (cancel $s$ on the right to check distinctness). It is disjoint from $R$ because $s\notin R$. Thus the eight elements are uniquely $r^i$ or $r^is$ for $0\le i<4$. Conjugation by $s$ is an @[automorphism of R]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut, so it sends the generator $r$ to one of the two generators $r,r^{-1}$. If it fixed $r$, the generators $r,s$ of $G$ would commute, and then so would all their products. Thus $srs^{-1}=r^{-1}$.

### The square of $s$ distinguishes the two nonabelian groups

Since $G/R$ has order two, $(sR)^2=R$, so $s^2\in R$. Write $s^2=r^j$. Conjugation by $s$ fixes $s^2$ but inverts every element of $R$, so $r^j=r^{-j}$. Thus $4\mid 2j$, and $s^2$ is either $1$ or $r^2$.

If $s^2=1$, the generators satisfy the @[dihedral presentation]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-presentation for the symmetry group $D_8$ of a square. If $s^2=r^2$, they satisfy the @[quaternion presentation]cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-presentation for $Q_8$. In each case the presentation gives a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms from the indicated group onto $G$, since $r,s$ generate. The source and target both have order eight, so this map is an @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism.

These last two groups really differ. In $D_8$ the half-turn and four reflections have order two, whereas $Q_8$ has @[just one element of order two]cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-orders. Both groups are nonabelian, which also distinguishes them from the first three. This gives exactly five types.
