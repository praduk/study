**Strategy.** Choose a nonzero nonunit among the coefficients and inspect the ideal it generates together with the variable.

True. By @[the field definition]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field choose a nonzero nonunit $a\in R$.

**Prove properness.** Consider $I=(a,x)$ (@[the generated ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max). Its constant coefficients lie in $(a)$, so $1\notin I$.

**Exclude a single generator.** If $I=(f)$, then $f$ divides the nonzero constant $a$. Degree additivity in a domain (@cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree) forces $f$ to be constant. But $f$ divides $x$, whose coefficient of $x$ is $1$. Comparing coefficients gives an inverse for $f$. This would make $I=R[x]$.

The contradiction exhibits an ideal violating @cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh.

**Definitions and results used** · @[Principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal · @[Units of a polynomial ring over a domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:polynomial-units
