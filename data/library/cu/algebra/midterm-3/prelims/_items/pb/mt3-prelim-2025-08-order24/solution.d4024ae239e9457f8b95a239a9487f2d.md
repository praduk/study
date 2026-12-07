### When the Sylow subgroup of order eight is unique

Since $24=2^3\cdot3$, a Sylow $2$-subgroup has order eight. By @[Sylow's theorem]cu:algebra:midterm-3:sylow:th:mt3-sylow, the number $n_2$ of these subgroups divides three and is odd, so $n_2=1$ or $3$. If $n_2=1$, conjugation by any group element must preserve the subgroup because it sends it to another subgroup of the same order. Thus the @[unique Sylow subgroup is normal]cu:algebra:midterm-3:sylow:th:mt3-sylow-normality and has the requested order eight.

### When three Sylow subgroups force a normal subgroup of order four

Suppose $n_2=3$. The @[Sylow (N)+ intersection corollary]cu:algebra:midterm-3:sylow:th:mt3-intersection uses the count modulo $p^2$. Here $p=2$ and $3\not\equiv1\pmod4$. It therefore yields two distinct Sylow subgroups $P,Q$ such that $D=P\cap Q$ has index two in both. Since $|P|=8$, this gives $|D|=8/2=4$.

By @[index-two normality]cu:algebra:midterm-3:foundations:th:mt3-index-two, conjugation by elements of $P$ or of $Q$ preserves $D$. Let $H=N_G(D)$ be its @[normalizer]cu:algebra:midterm-3:foundations:df:mt3-normalizer. We have $P,Q\le H$. Moreover $Q$ contains an element outside $P$, since otherwise it would be a subgroup of $P$ with the same order and equal $P$. Thus $H$ strictly contains $P$.

The order of $H$ is divisible by eight because it contains $P$, and it divides $24$ because $H\le G$, by @[Lagrange's theorem]cu:algebra:midterm-3:foundations:th:mt3-lagrange. Among divisors of $24$ the only multiples of eight are $8$ and $24$. Strict containment excludes $8$, so $H=G$. Every element of $G$ now preserves $D$ by conjugation, proving that $D$ is normal in the entire group. This supplies a normal subgroup of order four in the remaining case.
