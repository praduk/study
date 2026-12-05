**Strategy.** Use a multiplicative integer norm to constrain factors, then show an irreducible divides a square without dividing its base.

**Compute norms and recognize units.** Conjugation sends $x+y\sqrt{pq}$ to $x-y\sqrt{pq}$ and respects products, so the integer norm is multiplicative. It vanishes only at zero since $pq$ is not an integer square. A ring element is a unit exactly when its norm is $\pm1$: one direction uses multiplicativity, and in the other its conjugate divided by its norm is an inverse. See @[the quadratic norm]cu:algebra:final-exam-prep:ring-theory:s7-1:th:quadratic-norm and @[the definition of a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition.

**Test irreducibility and primality.** The integer $p$ has norm $p^2$. A factorization of $p$ into nonunits would give two absolute norms both equal to $p$, the only way to factor $p^2$ with both factors greater than one. But $x^2-pqy^2=\pm p$ would imply $x^2\equiv\pm p\pmod q$, excluded by hypothesis.

Hence $p$ is irreducible. It is not prime: it divides $(\sqrt{pq})^2=pq$ but does not divide $\sqrt{pq}$, whose $\sqrt{pq}$-coefficient is one. The coefficients here are unique because $\sqrt{pq}$ is irrational. In a UFD irreducibles are prime by @[irreducibles are prime in a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-irreducible-prime, giving the contradiction.

**Definitions and results used** · @[Irreducible element]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element · @[Associates]cu:algebra:final-exam-prep:ring-theory:s8-1:df:associates
