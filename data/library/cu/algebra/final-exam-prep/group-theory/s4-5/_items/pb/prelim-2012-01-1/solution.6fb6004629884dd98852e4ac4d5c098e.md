**(a) False. Choose disjoint order-two subgroups.** Take $G=S_3$, $p=2$, $H=\langle(12)\rangle$, and $P=\langle(23)\rangle$. Since $|S_3|=6$, $P$ is a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of $G$. Its intersection with $H$ has order one, whereas the Sylow subgroup of $H$ has order two.

**(b) True. Extend a chosen subgroup of $H$.** For each $Q\in\Syl_p(H)$, @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment gives a $P_Q\in\Syl_p(G)$ with $Q\le P_Q$. The intersection $P_Q\cap H$ is a $p$-subgroup of $H$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. It contains $Q$, whose order is the largest power of $p$ dividing $|H|$, so $P_Q\cap H=Q$.

**Count the extensions.** If $P_Q=P_{Q'}$, intersecting with $H$ gives $Q=Q'$. Thus $Q\mapsto P_Q$ is injective and $|\Syl_p(H)|\le |\Syl_p(G)|$.
