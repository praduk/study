First compare the largest element order. Then count nonidentity solutions of $x^2=1$ within each row of candidates.

1. **An element of order eight.** For $D_{16},QD_{16},M_{16}$ take $r$ of order eight, $s^2=1$ and $srs=r^a$ with $a=-1,3,5$, respectively. The rotation subgroup has one involution. Since $(r^i s)^2=r^{(1+a)i}$, there are respectively $8,4,2$ involutions outside it. The totals are $9,5,3$.

2. **All orders at most four.** In $C_2\times D_8$ and $C_2\times Q_8$, @[coordinate orders]cu:algebra:final-exam-prep:group-theory:s5-1:th:coordinates give $2\cdot6-1=11$ and $2\cdot2-1=3$ involutions. In the @[central product]cu:algebra:final-exam-prep:group-theory:s5-1:df:central-product $C_4*D_8$, let $c$ generate the central $C_4$ with $c^2=r^2$. Each element is uniquely $dc^j$ for $d\in D_8$ and $j=0,1$. For $j=0$ six choices give $d^2=1$; for $j=1$ two give $d^2=r^2$. Removing the identity leaves seven involutions.
