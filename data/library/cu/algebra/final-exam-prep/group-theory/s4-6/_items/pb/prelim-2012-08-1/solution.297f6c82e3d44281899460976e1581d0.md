### What a simple group of order $120$ would do on six points

Suppose such a @[simple group]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series $G$ exists. Since $120=5\cdot24$, @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $n_5\mid24$ and $n_5\equiv1\pmod5$, leaving $1$ or $6$. A unique Sylow $5$-subgroup would be @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal of order five, contradicting simplicity. Thus there are six.

Conjugation permutes those six subgroups, and @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy says any one can be moved to any other. Therefore the @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms $\varphi:G\to S_6$ is nontrivial. Its kernel is proper and normal, so simplicity forces it to be trivial. Furthermore $\operatorname{sgn}\circ\varphi:G\to\{1,-1\}$ must be trivial. Otherwise the same kernel argument would give an injection of a $120$-element group into a two-element group. By the @[sign criterion]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map, the image $H=\varphi(G)$ lies in $A_6$.

### Why the resulting index is impossible

Since $\varphi$ is injective, $|H|=120$. Its index in $A_6$ would be $(6!/2)/120=3$. Let $A_6$ act by left multiplication on these three cosets. The resulting @[coset action]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action $A_6\to S_3$ is nontrivial, since an element $a\notin H$ moves $H$ to the different coset $aH$.

But @[the alternating group A₆ is simple]cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating. Its nontrivial homomorphism into $S_3$ would have trivial kernel, requiring $360$ distinct images in a @[group of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order six. This contradiction rules out $H$ and hence the proposed simple group.
