Write $k=p^a$. If $k=1$ use the identity @[subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup. Otherwise let $\mathcal S$ be the $k$-element subsets of $G$. Its size $\binom{km}{k}$ is @[relatively prime]cu:algebra:final-exam-prep:df:integer-gcd to $p$. Indeed

$$
\binom{km}{k}=m\prod_{j=1}^{k-1}\frac{km-j}{k-j}.
$$

If $p^e$ is the exact power dividing $j<k$, both $km-j$ and $k-j$ have exactly that power of $p$, as is seen by dividing by $p^e$ and reducing modulo $p$. All such powers cancel, and $p\nmid m$.

@[Partition]cu:algebra:final-exam-prep:df:set-notation $\mathcal S$ by left translation. Some @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit has size prime to $p$, since otherwise the total would be divisible by $p$.

For a subset $A$ in it put $H=\Stab_G(A)=\{g\in G:gA=A\}$. This is a subgroup, and $gA=hA$ exactly when $h^{-1}g\in H$. Thus $|\Orb_G(A)|=[G:H]$. @[Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange now gives $p^a\mid |H|$.

For any fixed $x\in A$, the map $h\mapsto hx$ embeds $H$ into $A$, so $|H|\le k$. It follows that $|H|=p^a$.

**Uses** · @[stabilizers and kernels]cu:algebra:final-exam-prep:group-theory:s2-2:th:stabilizer-kernel · @[coset equality]cu:algebra:final-exam-prep:group-theory:s3-1:th:coset-equality · @[group actions]cu:algebra:final-exam-prep:group-theory:s1-7:df:actions · @[equivalence classes partition a set]cu:algebra:final-exam-prep:th:equivalence-partition · @[prime divisibility]cu:algebra:final-exam-prep:th:prime-factorization · @[count of fixed-size subsets]cu:algebra:final-exam-prep:th:binomial-coefficients
