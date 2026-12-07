### (a) A fixed Sylow subgroup can miss $H$

The assertion is false. In $G=S_3$ take $p=2$ and

$$
H=\{1,(1\,2)\},\qquad P=\{1,(2\,3)\}.
$$

A @[Sylow 2-subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of $G$ has order two because $|S_3|=6$. Thus $P$ qualifies. But the @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation differ, so $P\cap H=\{1\}$. The subgroup $H$ is itself a $2$-group, and its unique Sylow $2$-subgroup is all of $H$, of order two. The intersection is too small.

### (b) Every Sylow subgroup of $H$ has a distinct extension

The inequality is true. Start with a Sylow subgroup $Q$ **in $H$**. It is also a $p$-subgroup of $G$, so @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment lets us choose a Sylow subgroup $P_Q$ of $G$ containing it. Now

$$
Q\ \le\ H\cap P_Q\ \le\ H.
$$

The intersection has $p$-power order by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, since it is a subgroup of $P_Q$. But $Q$ already has the largest $p$-power order possible in $H$. The containment therefore forces $H\cap P_Q=Q$.

There may be several choices of extension for a given $Q$. Nevertheless, if two chosen extensions are equal, intersecting them with $H$ recovers the same $Q$. Thus $Q\mapsto P_Q$ is an injection, and $|\Syl_p(H)|\le|\Syl_p(G)|$.
