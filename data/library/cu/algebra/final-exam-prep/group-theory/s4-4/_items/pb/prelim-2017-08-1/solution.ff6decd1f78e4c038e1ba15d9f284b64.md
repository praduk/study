### Why a proper normal subgroup is central

Let $N\trianglelefteq G$ be proper. It is finite by hypothesis. Because it is normal, each $g\in G$ @[acts on]cu:algebra:final-exam-prep:group-theory:s1-7:df:actions $N$ by $n\mapsto gng^{-1}$. These maps are automorphisms with inverses obtained from $g^{-1}$. They define a @[conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action $G\to\Aut(N)$, whose kernel is

$$
C_G(N)=\{g\in G:gn=ng\text{ for every }n\in N\}.
$$

Writing $|N|=m$, each automorphism of $N$ is a permutation of its $m$ elements. Hence $|\operatorname{Aut}(N)|\le m!$, which bounds the image of the conjugation map as well. By the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, the kernel has @[finite index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index in $G$.

If this kernel were finite as well, $G$ would be a finite union of cosets of a finite subgroup and would itself be finite. Thus $C_G(N)$ is infinite. No @[proper subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup of $G$ is infinite, so $C_G(N)=G$. This says every member of $N$ commutes with every member of $G$, proving $N\subseteq Z(G)$.

### Why the central quotient is infinite and simple

Let $Z=Z(G)$. It is proper because $G$ is @[nonabelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group, so it is finite. If $G/Z$ were finite, $G$ would again be a finite union of finite cosets. Hence $G/Z$ is infinite.

Under the @[quotient map]cu:algebra:final-exam-prep:group-theory:s3-1:df:quotient-projection $\pi:G\to G/Z$, any proper normal subgroup $M$ of $G/Z$ has a proper normal @[inverse image]cu:algebra:final-exam-prep:df:maps-and-images $\pi^{-1}(M)$ containing $Z$, by @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso. The first part forces this inverse image to lie inside $Z$, so it equals $Z$. Its image $M$ is therefore trivial. The quotient is nontrivial and has no nontrivial proper normal subgroup, which proves @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series.

Finally, let $B$ be any proper subgroup of $G/Z$, even if it is not normal. Its inverse image is a proper subgroup of $G$, because $\pi$ is onto. The inverse image is therefore finite, and its image $B$ is finite too.
