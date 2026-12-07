### The prime-power case

By @[Sylow existence]cu:algebra:final-exam-prep:group-theory:s3-2:th:sylow-existence, choose $P\le G$ of order $p^e$ and index $|G|/p^e=m$. If $m=1$, then $G$ itself is a nontrivial finite $p$-group. Its @[center is nontrivial]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p, and the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center is proper because $G$ is @[nonabelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. The center is normal, since conjugation fixes each of its elements. Hence $G$ is not simple.

### If $m>1$, look at the stabilizer of one coset

Let $G$ @[act on]cu:algebra:final-exam-prep:group-theory:s1-7:df:actions the $m$ @[left cosets]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets of $P$ by left multiplication. This gives a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action $\rho:G\to S_m$. Since $m>1$, some $g\notin P$ sends the coset $P$ to the different coset $gP$. Thus the image is nontrivial. Therefore $\ker\rho$ is a proper normal subgroup. If $G$ were @[simple]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series, this kernel would have to be trivial and $\rho$ would be injective.

Every $u\in P$ fixes the coset $P$, since $uP=P$. Hence the subgroup $\rho(P)$ acts by permutations fixing one specified letter. The full stabilizer of that letter in $S_m$ has order $(m-1)!$, because an arbitrary permutation of the other $m-1$ letters extends uniquely by fixing this one. We have proved $\rho(P)$ is contained in this stabilizer. Injectivity would give $|\rho(P)|=|P|=p^e$. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange this forces $p^e\mid(m-1)!$, contrary to the hypothesis. Thus simplicity is impossible.
