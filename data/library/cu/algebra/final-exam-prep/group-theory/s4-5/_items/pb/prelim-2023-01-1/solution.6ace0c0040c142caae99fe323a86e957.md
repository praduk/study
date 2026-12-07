### Count the elements of order $23$

By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, $n_{23}\mid24$ and $n_{23}\equiv1\pmod{23}$. Hence $n_{23}=1$ or $24$. A unique subgroup of order $23$ is @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal, which already proves the group is not simple. Suppose therefore that there are $24$.

Each contributes $22$ @[elements of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order $23$, with no repetition because each such element @[generates its subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. This uses up $24\cdot22=528$ elements, leaving $552-528-1=23$ nonidentity elements of other orders.

### The few remaining elements constrain $n_3$

Since $3$ occurs to the first power in $552$, each Sylow $3$-subgroup contributes two different nonidentity elements. The contributions are disjoint, so $2n_3\le23$, or $n_3\le11$. Sylow counting also requires $n_3\mid184=8\cdot23$. Its divisors at most eleven are $1,2,4,8$, and only $1$ and $4$ are one modulo three. A count of one again gives a proper nontrivial @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality.

### A count of four supplies a normal kernel

In the last case, let $G$ permute the four Sylow $3$-subgroups by conjugation. The resulting @[action homomorphism]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation $\varphi:G\to S_4$ moves any one of the four to any other by @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy. Hence its kernel is proper. The kernel is also nontrivial, because an injection of a $552$-element group into a $24$-element group is impossible. Thus $\ker\varphi$ is a proper nontrivial normal subgroup. We have ruled out a @[simple group]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series in every case.
