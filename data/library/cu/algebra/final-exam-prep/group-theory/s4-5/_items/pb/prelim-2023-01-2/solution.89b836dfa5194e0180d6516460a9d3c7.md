### Use the normal subgroup of order seven

Since $63=7\cdot9$, @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $n_7\mid9$ and $n_7\equiv1\pmod7$. Of $1,3,9$, only $1$ qualifies. Thus the @[unique Sylow 7-subgroup is normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Write it as $P=\langle a\rangle$ with $a$ of order seven by the @[prime-order group theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group.

To produce order $21$, we seek an element of order three that commutes with $a$. Let $S$ be a Sylow $3$-subgroup of order nine. Normality of $P$ gives a @[conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action $\varphi:S\to\Aut(P)$. We have $|\Aut(P)|=6$ because a generator has @[six possible generator images]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut. Thus $|\varphi(S)|$ divides $6$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange and divides $9$ by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. The image order is $1$ or $3$, so $|\ker\varphi|=9$ or $3$. In either case @[Cauchy’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:cauchy gives an element $b\in\ker\varphi$ of order three. Kernel membership says $bab^{-1}=a$, as desired.

### Compute the order of $ab$

Because $a,b$ commute, $(ab)^k=1$ gives $a^k=b^{-k}$. This common value belongs to both $\langle a\rangle$ and $\langle b\rangle$. The order of their intersection divides both seven and three, so the intersection is trivial. Hence both powers equal one, forcing $7\mid k$ and $3\mid k$. Conversely $(ab)^{21}=a^{21}b^{21}=1$. The least positive exponent giving one is therefore $21$.
