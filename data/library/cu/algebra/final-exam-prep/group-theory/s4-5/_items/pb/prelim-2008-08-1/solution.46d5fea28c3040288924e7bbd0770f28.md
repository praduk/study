### Which Sylow counts would simplicity require?

A @[simple group]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series has no proper nontrivial @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality. Here both a Sylow $13$-subgroup and a Sylow $5$-subgroup have prime order and are proper. If either is unique, it is @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal and we are done.

Suppose neither is unique. The @[Sylow counting conditions]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow require $n_{13}\mid40$ and $n_{13}\equiv1\pmod{13}$. The integers from $1$ to $40$ with that residue are $1,14,27,40$. Neither $14$ nor $27$ divides $40$, and uniqueness was excluded, so $n_{13}=40$. For $n_5$ the divisors of $104$ are $1,2,4,8,13,26,52,104$. Only $1,26$ are one modulo five, forcing $26$.

### Counting the elements those subgroups would contain

Every nonidentity element of a @[subgroup of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group generates that subgroup. Thus the forty subgroups of order thirteen supply $40\cdot12=480$ distinct @[elements of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order thirteen. The twenty-six subgroups of order five likewise supply $26\cdot4=104$ distinct elements of order five. The two sets are disjoint because an element has only one order.

Together they would require $480+104=584$ distinct elements in a group of order $520$. This contradiction forces at least one of the two @[Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language to be normal, so $G$ cannot be simple.
