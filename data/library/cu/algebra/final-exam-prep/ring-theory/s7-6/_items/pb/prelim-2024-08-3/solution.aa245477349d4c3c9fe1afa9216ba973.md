**Strategy.** Use the two square roots of minus one modulo five for the first quotient, and a square-zero class for the second.

**(a)** Use $I=(5)$. The map $\Z[i]\to\F_5\times\F_5$ sending $a+bi$ to $(a+2b,a-2b)\bmod 5$ is a ring map, since both $2$ and $-2$ square to $-1$ modulo $5$. The two outputs uniquely determine the residues of $a,b$: their sum gives $2a$ and their difference $4b$, both coefficients @[invertible modulo]cu:algebra:final-exam-prep:th:invertible-residue $5$. Every pair occurs, and the kernel consists precisely of $a+bi$ with $5$ dividing both coefficients, i.e. $(5)$. The @[ring first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso gives the required quotient.

This map realizes the two evaluation factors in the @[Chinese remainder theorem]cu:algebra:final-exam-prep:ring-theory:s7-6:th:crt.

**(b)** Take $\Z/4\Z$. The odd classes are units, so every proper ideal is contained in $\{0,2\}$ by the @[unit ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:unit-ideal-test. This ideal is maximal since its quotient is $\F_2$ by @[the maximal quotient criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field. It is therefore the unique maximal ideal. The class $2$ is nonzero and has square zero, so the ring cannot be a field.

**Definitions and results used** · @[Direct product of rings]cu:algebra:final-exam-prep:ring-theory:s7-1:df:product-ring · @[Local ring]cu:algebra:final-exam-prep:ring-theory:s7-4:df:local-ring
