### A normal subgroup of order thirteen

Let $n_{13}$ be the number of Sylow $13$-subgroups. The @[Sylow counting conditions]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow say $n_{13}$ divides eight and is congruent to one modulo thirteen. The only positive integer at most eight with that residue is one. Thus the subgroup $P$ of order thirteen is @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. It is @[cyclic of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group, hence @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group and @[solvable]cu:algebra:final-exam-prep:group-theory:s3-4:df:solvability. The quotient $G/P$ has order $104/13=8$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

### Why the quotient of order eight is solvable

We can prove more generally that every finite $p$-group $H$ is solvable by induction on its order. The trivial group is solvable. For a nontrivial $H$, the @[center theorem for finite p-groups]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p gives a @[nontrivial center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center $Z(H)$. The center is abelian, so its @[commutator subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:derived-subgroup is trivial and it is solvable. Its quotient $H/Z(H)$ is a smaller $p$-group, since $|Z(H)|>1$ and $|H/Z(H)|$ divides $|H|$. Thus the quotient is solvable by induction. The @[solvable extension theorem]cu:algebra:final-exam-prep:group-theory:s3-4:th:solvable-extension then makes $H$ solvable.

Apply this argument to the $2$-group $G/P$. Now $P$ and $G/P$ are both solvable, and $P$ is normal in $G$. A second application of the extension theorem proves $G$ is solvable.
