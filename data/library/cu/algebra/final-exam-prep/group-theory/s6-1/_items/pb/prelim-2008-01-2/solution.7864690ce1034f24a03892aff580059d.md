**Strategy.** Find an abelian normal prime-power subgroup in the last nonzero derived term. Compare a maximal subgroup with that normal subgroup and induct on the group order.

1. **Check the trivial-group boundary.** Part (a) needs $G\ne1$. For the trivial group its conclusion is false, and (b) is vacuous.

2. **Find a characteristic abelian subgroup.** Assume $G\ne1$. Its derived series reaches $1$ by @[the derived-series criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-series. The last nontrivial term $D$ is abelian and characteristic (every automorphism preserves commutators, hence every term).

3. **Extract a normal prime-power subgroup.** Choose a prime dividing $|D|$. Its Sylow subgroup $A$ is unique since $D$ is abelian, hence characteristic in $D$ and normal in $G$. It is nontrivial abelian of prime power order by @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow and @[A characteristic subgroup of a normal subgroup is normal]cu:algebra:final-exam-prep:group-theory:s4-4:th:characteristic-in-normal.

4. **Treat a maximal subgroup missing that subgroup.** For (b), induct on $|G|$ and let $M$ be a maximal proper subgroup (@[Maximal subgroup]cu:algebra:final-exam-prep:group-theory:s6-1:df:maximal-subgroup). If $A\not\le M$, then $AM$ is a subgroup properly containing $M$, hence $G=AM$. Thus $[G:M]=[A:A\cap M]$ is a nontrivial power of the prime dividing $|A|$, by @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size.

5. **Induct in the quotient.** If $A\le M$, then $M/A$ is maximal in the strictly smaller solvable quotient $G/A$ by @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso and @[the derived-series criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-series. The induction hypothesis there gives the same index $[G/A:M/A]=[G:M]$. The trivial group starts the induction.
