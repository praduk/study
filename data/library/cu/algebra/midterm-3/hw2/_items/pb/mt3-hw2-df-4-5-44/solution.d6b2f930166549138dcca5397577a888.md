**Strategy.** Use N/C ↪ Aut(P), remove the p-part using P ≤ C, and compare prime divisors.

Write $|P|=p^a$, $N=N_G(P)$, and $C=C_G(P)$. Conjugation embeds $N/C$ into $\Aut(P)$, whose order is $p^{a-1}(p-1)$. Since $P$ is abelian, $P\le C\le N$. As $P$ is Sylow in $N$, the index $[N:C]$ is prime to $p$. Consequently $[N:C]\mid(p-1)$. But $[N:C]$ also divides $|G|$, and every prime divisor of $|G|$ is at least $p$. No integer greater than $1$ can satisfy both conditions. Thus $[N:C]=1$.

**Check.** this concludes equality of the normalizer and centralizer, not that either equals all of $G$.

**Sources** · @[conjugation and the normalizer–centralizer theorem]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action · @[automorphisms of a cyclic group]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut · @[Sylow subgroups and normalizers]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language · @[Lagrange’s theorem and the index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.
