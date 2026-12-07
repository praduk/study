### (a) Find a nontrivial abelian normal subgroup of prime-power order

The trivial group is finite and @[solvable]cu:algebra:final-exam-prep:group-theory:s3-4:df:solvability and has no nontrivial subgroup. Thus (a) requires $G\ne1$. For $G=1$ part (b) is vacuous because there is no @[maximal proper subgroup]cu:algebra:final-exam-prep:group-theory:s2-4:df:maximal-subgroup.

Assume $G\ne1$. The @[derived series]cu:algebra:final-exam-prep:group-theory:s6-1:df:derived repeatedly replaces a group by its @[commutator subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:derived-subgroup. By the @[derived-series criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-series it reaches $1$ after finitely many steps. Let $D$ be its last nontrivial term. Then $[D,D]=1$, so $D$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. Each automorphism takes @[commutators]cu:algebra:final-exam-prep:group-theory:s5-4:df:commutators to commutators and hence preserves each successive term of the series. In particular $D$ is characteristic and therefore normal in $G$.

Choose a prime $p\mid |D|$ and a Sylow $p$-subgroup $A$ of $D$. All Sylow $p$-subgroups of $D$ are @[conjugate in D]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, and conjugation inside the abelian group $D$ fixes every element. Thus $A$ is unique. Every automorphism of $D$ preserves its order and must send $A$ to itself. Hence $A$ is @[characteristic in]cu:algebra:final-exam-prep:group-theory:s4-4:df:characteristic-subgroup $D$ and @[normal in G]cu:algebra:final-exam-prep:group-theory:s4-4:th:characteristic-in-normal. It is abelian as a subgroup of $D$ and nontrivial of prime-power order by construction.

### (b) Compare a maximal subgroup with $A$

Induct on $|G|$, starting with the trivial group. Let $M$ be a @[maximal proper subgroup]cu:algebra:final-exam-prep:group-theory:s6-1:df:maximal-subgroup of nontrivial $G$, and choose $A$ as in (a).

If $A\not\le M$, the product $AM$ is a subgroup since $A$ is normal, and it properly contains $M$ because it contains an element of $A$ outside $M$. Maximality forces $AM=G$. The @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size gives

$$
[G:M]=\frac{|AM|}{|M|}=\frac{|A|}{|A\cap M|}.
$$

Both orders in the ratio are powers of $p$, and $A\cap M$ is proper in $A$. Thus the index is a positive power of $p$.

If $A\le M$, form the strictly smaller group $G/A$, which is @[solvable as a quotient]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-subgroup-image. By @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso, any subgroup strictly between $M/A$ and $G/A$ would lift to one strictly between $M$ and $G$, so $M/A$ is maximal. The induction hypothesis makes $[G/A:M/A]$ a prime power. To see that the indices agree, use $|G/A|=|G|/|A|$ and $|M/A|=|M|/|A|$. Then

$$
[G/A:M/A]=\frac{|G|/|A|}{|M|/|A|}
=\frac{|G|}{|M|}=[G:M].
$$

This proves (b) in both cases.
