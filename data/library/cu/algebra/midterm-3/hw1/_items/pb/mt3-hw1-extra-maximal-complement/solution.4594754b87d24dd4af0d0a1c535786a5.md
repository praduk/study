**Strategy.** Orbit counting produces a P-invariant Sylow subgroup; maximality upgrades every nontrivial invariant subgroup to all of G; apply this again to the characteristic center.

Put $X=G\semid P$. Maximality is proper, so $G\ne1$. If a nontrivial subgroup $A\le G$ is $P$-invariant, then

$$
P<A\semid P\le X,
$$

and maximality forces $A=G$.

**Find an invariant Sylow subgroup.** If $p\mid|G|$, choose $q=p$; then $n_q(G)\equiv1\pmod p$. If $p\nmid|G|$, choose any prime $q\mid|G|$; then $n_q(G)\mid|G|$, so $p\nmid n_q(G)$. In either case $P$ acts on $\Syl_q(G)$, whose cardinality is not divisible by $p$. Its orbits have $p$-power sizes. Reducing the orbit count modulo $p$ shows that at least one orbit has size $1$. Thus some Sylow $q$-subgroup $Q$ is $P$-invariant. Since $Q\ne1$, the first paragraph gives $G=Q$.

**Force abelianity.** Now $G$ is a nontrivial finite $q$-group, so $Z(G)\ne1$. The center is characteristic in $G$, hence preserved by the action of $P$. Apply the same maximality argument with $A=Z(G)$ to obtain $Z(G)=G$.

The fixed point in the Sylow set is an invariant **subgroup**. Its elements can move under the action.

**Sources** · @[the orbit-counting lemma and fixed-point congruence]cu:algebra:final-exam-prep:group-theory:s4-1:th:burnside · @[the Sylow theorems]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow · @[the semidirect-product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split · @[Maximal subgroup]cu:algebra:midterm-3:foundations:df:mt3-maximal-subgroup · @[characteristic subgroups and automorphisms]cu:algebra:final-exam-prep:group-theory:s4-4:df:automorphisms · @[centralizers and normalizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal · @[the center of a finite p-group and groups of order p²]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p.
