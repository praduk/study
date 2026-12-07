**Clear denominators.** Write $f=AB$ over $K$. Clearing denominators and separating @[content]cu:algebra:final-exam-prep:ring-theory:s9-3:df:polynomial-content gives $A=aA_0,\ B=bB_0$ where $A_0,B_0$ are primitive and $a,b\in K^\times$.

**Absorb the scalar.** Write $ab=u/v$ in lowest terms. If a prime divides $v$, then $vf=uA_0B_0$ shows it divides every coefficient of $A_0B_0$ since it does not divide $u$. This contradicts @[Gauss’s lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:gauss. Thus $ab\in R$ and $f=((ab)A_0)B_0$ is the required factorization.

**Return to @[irreducibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element.** A @[primitive polynomial]cu:algebra:final-exam-prep:ring-theory:s9-3:df:primitive has no constant @[nonunit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit divisor. Every proper factorization over $R$ therefore remains proper over $K$, and the preceding steps prove the converse.
