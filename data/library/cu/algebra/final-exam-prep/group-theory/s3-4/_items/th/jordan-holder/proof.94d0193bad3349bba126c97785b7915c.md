Induct on $|G|$, starting with the empty series for $1$. Compare penultimate terms $M,N$ of two series. Each is maximal proper normal by @[maximal proper normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-4:df:maximal-normal-subgroup. If $M=N$, induct on that group and append the common final factor $G/M$.

Otherwise neither contains the other. The normal product $MN$ strictly contains $M$ and so equals $G$: it is a subgroup by @[the subgroup product criterion]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products, and conjugation preserves both factors.

Put $D=M\cap N$. @[The second isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:second-iso gives $M/D\cong G/N$ and $N/D\cong G/M$. Both are simple.

By @[existence of a composition series]cu:algebra:final-exam-prep:group-theory:s3-4:th:composition-existence take a series of $D$; appending $M$ or $N$ yields series for the respective subgroup.

Induction applied inside each identifies its factors with those of the original series up to that point. Appending $G$, both complete lists contain the factors of $D$ plus one copy each of $G/M$ and $G/N$.
