**Strategy.** Encode an index-$n$ subgroup as the inverse image of a point stabilizer in a permutation representation. Count representations using a finite generating set.

1. **Identify the point stabilizer.** (a) $gH=H$ exactly when $g\in H$, so the stabilizer is $H$ (@cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action).

2. **Count possible homomorphisms.** (b) With $d$ generators, their images determine the map by @[homomorphisms on generators]cu:algebra:final-exam-prep:group-theory:s1-6:th:homomorphism-generators. Each image has at most $n!$ possibilities (@cu:algebra:final-exam-prep:group-theory:s1-3:th:symmetric-order); at most $(n!)^d$ homomorphisms exist.

3. **Recover each subgroup as an inverse image.** (c) For each $H$ of index $n$, label its cosets $1,\ldots,n$ with $H$ labeled $1$. By @cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation this gives $\rho:G\to S_n$ with $H=\rho^{-1}(\Stab_{S_n}(1))$ by (a). Every such $H$ is therefore among the finitely many inverse images of this fixed stabilizer given by (b).
