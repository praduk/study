### Why it helps to complement a Sylow subgroup twice

For a finite group, the @[nilpotence criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite says it suffices to show every Sylow subgroup is normal. Fix a prime $p$ dividing $|G|$, and let $P$ be a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language with $|P|=p^a$ and $|G|=p^am$, $p\nmid m$.

By hypothesis, $P$ has a normal @[complement]cu:algebra:final-exam-prep:group-theory:s5-5:df:complement $N$. Thus $PN=G$ and $P\cap N=\{1\}$. The @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size reduces to $|G|=|P||N|$, giving $|N|=m$. At this stage the @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality we have been given is $N$; we still need normality of $P$.

### Obtain a normal subgroup with the full Sylow order

Apply the same hypothesis to the subgroup $N$. Its normal complement $M$ satisfies $NM=G$ and $N\cap M=\{1\}$, so $|M|=|G|/|N|=p^a$. Therefore $M$ is a **normal** Sylow $p$-subgroup. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, $P=gMg^{-1}$ for some $g\in G$. Normality of $M$ gives $gMg^{-1}=M$, hence $P=M$ is normal.

The argument works for every prime dividing $|G|$. Thus the criterion gives @[nilpotence]cu:algebra:final-exam-prep:group-theory:s6-1:df:nilpotent-class. If $G$ is trivial it is nilpotent by definition.
