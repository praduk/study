@[By Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, $|P\cap N|=p^c$ with $c\le b$, since the intersection is a subgroup of both $P$ and $N$. Normality of $N$ makes $PN$ a subgroup, of order
$$
|PN|=\frac{|P||N|}{|P\cap N|}=p^{a+b-c}n.
$$
This order divides $p^am$, with $p\nmid m$, so $a+b-c\le a$. Hence $c=b$. The @[second isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:second-iso now gives $PN/N\cong P/(P\cap N)$ of order $p^{a-b}$.

```tikzcd
\begin{tikzcd}
	& G & \\
	& NP \\
	N && P \\
	& {N\cap P}
	\arrow[no head, from=1-2, to=2-2]
	\arrow[no head, from=2-2, to=3-3]
	\arrow["\shortmid"{marking}, no head, from=3-1, to=2-2]
	\arrow["\shortmid"{marking}, no head, from=3-3, to=4-2]
	\arrow[no head, from=4-2, to=3-1]
\end{tikzcd}
```

**Uses** · @[Hall and Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s3-3:df:hall-sylow · @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products · @[prime divisibility]math:num:divisibility:th:prime-factorization
