**Strategy.** Evaluate both generators at zero to get properness, then bound the degree of a possible common divisor in each variable.

**Show properness.** Evaluation at $(0,0)$ kills both generators but sends $1$ to $1$, so the @[generated ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max is proper.

**Test a hypothetical generator.** If $(x,y)=(h)$ then $h$ divides both $x$ and $y$. In the domain $\Q[x][y]$ the @[degree in the chosen variable adds under multiplication]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree; applying this to $x=hu$ forces $\deg_y h=0$. Using $y=hv$ and the $x$-degree likewise gives $\deg_x h=0$.

Hence $h$ is a nonzero rational constant, thus a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit. Its ideal would be the whole ring, contrary to properness.

**Definitions and results used** · @[Evaluation homomorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism · @[Principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal
