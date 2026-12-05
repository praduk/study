**Strategy.** Separate the prime-power case. In the other case simplicity would give a faithful action on the Sylow subgroup’s cosets, forcing a divisibility contradicted by the hypothesis.

1. **Treat the prime-power case.** Take $P$ of order $p^e$ by @cu:algebra:final-exam-prep:group-theory:s3-2:th:sylow-existence. If $m=1$, $G$ is a nonabelian $p$-group whose center is nontrivial by @cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p and proper by noncommutativity.

2. **Build a faithful coset action.** If $m>1$, let $G$ act on the $m$ cosets of $P$. The action is transitive and nontrivial, so simplicity would make it faithful by @cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action and @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series.

3. **Bound the point stabilizer.** But $P$ fixes the point $P$, so under this embedding it belongs to a point stabilizer of $S_m$, of order $(m-1)!$. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange this forces $p^e\mid(m-1)!$, a contradiction.
