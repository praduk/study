Let $\pi:G\to G/N$ be projection. Preimages of subgroups are subgroups by the @[subgroup test]cu:algebra:final-exam-prep:group-theory:s2-1:th:subgroup-criterion, and contain $N$. Surjectivity gives $\pi(\pi^{-1}(U))=U$. Also $\pi^{-1}(\pi(A))=A$ for $N\le A$, since $gN=aN$ implies $g\in aN\subseteq A$.

These inverse maps preserve inclusion, so they preserve greatest lower and least upper bounds.

For $A\le B$ the map $bA\mapsto (bN)(A/N)$ is onto the cosets in $B/N$ and is injective since equality is equivalent to $b_2^{-1}b_1\in A$.

For $A\le B$ and $b\in B$, the image of $bAb^{-1}$ is $(bN)(A/N)(bN)^{-1}$, and $bAb^{-1}$ contains $N$. The inverse correspondence therefore gives $A\trianglelefteq B$ exactly when $A/N\trianglelefteq B/N$, including $B=G$.

**Uses** · @[the quotient group law]cu:algebra:final-exam-prep:group-theory:s3-1:th:quotient-law · @[fibers are kernel cosets]cu:algebra:final-exam-prep:group-theory:s3-1:th:fiber-theorem · @[subgroup lattices]cu:algebra:final-exam-prep:group-theory:s2-5:df:lattice · @[coset equality]cu:algebra:final-exam-prep:group-theory:s3-1:th:coset-equality
