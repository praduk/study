### When there is one Sylow $2$-subgroup

A Sylow $2$-subgroup has order $8$ because $24=2^3\cdot3$. By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, the number $n_2$ of such subgroups divides $3$ and is odd. Thus $n_2=1$ or $3$. If there is just one, conjugation by any element of $G$ sends it to another subgroup of order eight, hence to itself. This is the @[normality criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal, and gives the required subgroup in this case.

### When there are three Sylow $2$-subgroups

Call the three subgroups $P_1,P_2,P_3$. Each $g\in G$ permutes them by $P_i\mapsto gP_i g^{-1}$. Recording this permutation gives an @[action homomorphism]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation $\varphi:G\to S_3$. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, each of the three can be sent to either of the others. Thus the @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit of $P_1$ under the image $I=\varphi(G)$ has size three.

By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, $|I|=3|\operatorname{Stab}_I(P_1)|$, so $3$ divides $|I|$. Also $I\le S_3$, so $|I|$ divides six by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. The only possibilities are three and six.

The kernel consists of the elements preserving all three subgroups @[under conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation. A kernel is normal, and the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives $|\ker\varphi|=24/|I|$. This is eight when the image has order three and four when the image has order six. Either size proves the claim.
