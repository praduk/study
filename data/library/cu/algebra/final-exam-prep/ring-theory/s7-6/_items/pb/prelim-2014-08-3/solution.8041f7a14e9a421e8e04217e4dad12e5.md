**Strategy.** Write one as a sum of elements of the two ideals, then look for a shared nonzero element their product misses in a counterexample.

**(a)** Each summand in a sum of products $ij$ lies in both ideals, so $IJ\subseteq I\cap J$ by @[ideal sums and products]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations. Comaximality (@cu:algebra:final-exam-prep:ring-theory:s7-6:df:comaximal-products) gives $1=u+v$ with $u\in I$, $v\in J$. For $z\in I\cap J$, $z=uz+zv\in IJ$. This proves the reverse inclusion and is the two-ideal step in @cu:algebra:final-exam-prep:ring-theory:s7-6:th:crt.

**(b)** Take $R=\Z$, $I=J=(2)$. The sum and intersection are both $(2)$, whereas $IJ=(4)$ omits $2$.
