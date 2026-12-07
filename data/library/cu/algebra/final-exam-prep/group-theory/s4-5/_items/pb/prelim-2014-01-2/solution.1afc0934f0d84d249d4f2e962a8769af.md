### Find the two prime-order subgroups

Factor $143=11\cdot13$. By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, $n_{13}$ divides $11$ and is one modulo $13$. Of $1,11$ only $1$ qualifies. Likewise $n_{11}$ divides $13$ and is one modulo $11$, whereas $13\equiv2\pmod{11}$. There is a unique subgroup $P$ of order $11$ and a unique subgroup $Q$ of order $13$. Both are @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal.

Their intersection is trivial since its order divides both $11$ and $13$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. To see why the two subgroups commute elementwise, take $a\in P$ and $b\in Q$. Consider

$$
c=aba^{-1}b^{-1}=a(ba^{-1}b^{-1}).
$$

The first expression lies in $Q$ since $aba^{-1}\in Q$. The second lies in $P$ since $ba^{-1}b^{-1}\in P$. Hence $c=1$, which gives $ab=ba$.

### Construct one element generating all of $G$

Choose nonidentity $a\in P$ and $b\in Q$. They have orders eleven and thirteen by the @[prime-order group theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. For $k>0$, commutativity gives $(ab)^k=a^kb^k$. Thus $(ab)^k=1$ implies $a^k=b^{-k}\in P\cap Q=\{1\}$, forcing both $11\mid k$ and $13\mid k$. Conversely $k=143$ makes both powers one. The least positive such $k$ is therefore $143$. The powers of $ab$ give $143$ distinct elements, exhausting $G$. Hence $G$ is @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic.
