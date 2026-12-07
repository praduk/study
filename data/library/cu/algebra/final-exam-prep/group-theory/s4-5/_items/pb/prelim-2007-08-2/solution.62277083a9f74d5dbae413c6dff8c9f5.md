### One of the subgroups of order five or seven must be normal

Write $105=3\cdot5\cdot7$. Let $P$ and $Q$ be @[Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of orders five and seven, respectively. The @[Sylow counting conditions]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow say $n_5\mid21$ and $n_5\equiv1\pmod5$, so $n_5=1$ or $21$. Likewise $n_7\mid15$ and $n_7\equiv1\pmod7$, so $n_7=1$ or $15$.

Each nonidentity element of a @[prime-order subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group generates it. Thus each element counted for these subgroups is counted only once. If both large counts occurred, there would be $21\cdot4+15\cdot6=174$ nonidentity elements, exceeding $105$. At least one count is one, making $P$ or $Q$ @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal.

### Why their generators commute

If $Q$ is normal, conjugation by $P$ gives a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action $P\to\Aut(Q)$. Its image has order dividing $5$ because it is a quotient of $P$ by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. Its order also divides $6$ because a generator of $Q$ has six possible images under an @[automorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut. These divisibilities force the image to have order one. If $P$ is normal, reverse the roles. The image of $Q\to\Aut(P)$ has order dividing $7$ and $4$, so again it is trivial. In either case $ba b^{-1}=a$ for $a\in P,b\in Q$.

Choose generators $a,b$ of the two subgroups. Then $(ab)^k=1$ precisely when $a^k=b^{-k}$. The common value lies in $P\cap Q$, whose order divides both five and seven by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, so it must be $1$. Consequently $(ab)^k=1$ exactly when $5\mid k$ and $7\mid k$. The least positive such $k$ is $35$.
