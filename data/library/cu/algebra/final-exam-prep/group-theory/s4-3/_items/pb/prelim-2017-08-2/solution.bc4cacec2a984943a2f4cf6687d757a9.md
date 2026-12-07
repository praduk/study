### Turn possible set sizes into subgroup indices

For a @[transitive action]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action on a nonempty $X$, choose $x\in X$. Its @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit is all of $X$, so @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|X|=[A_4:\Stab_{A_4}(x)]$. Conversely, each subgroup $H$ gives a transitive action on its @[left cosets]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets, since $ba^{-1}$ sends $aH$ to $bH$. Thus we need exactly the subgroup indices of $A_4$.

The @[sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map on $S_4$ has kernel $A_4$ and takes both signs, so $|A_4|=4!/2=12$. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange the possible subgroup orders divide $12$. Orders $1,2,3,4,12$ are attained, respectively, by the identity subgroup, $\langle(12)(34)\rangle$, $\langle(123)\rangle$, the four-element group consisting of $1$ and the three double @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation, and $A_4$. The four-element set is closed because each @[double transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation squares to $1$ and the product of any two distinct ones is the third.

### Exclude an order-six subgroup

A subgroup of order six would have @[index two and be normal]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two, yielding a surjective @[quotient map]cu:algebra:final-exam-prep:group-theory:s3-1:df:quotient-projection $A_4\to C_2$ with six-element kernel. Every $3$-cycle would have to be in that kernel. In fact its image has cube $1$, and among the two elements of $C_2$ only the identity has cube $1$.

Choosing the omitted letter in four ways and cycling the remaining three in either direction gives eight different $3$-cycles. Together with the identity these would require at least nine places in the kernel, a contradiction. Thus the realized subgroup orders above are the complete list. Dividing $12$ by those orders gives the possible sizes $\boxed{1,3,4,6,12}$.
