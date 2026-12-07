### What would a factorization of the conic look like?

The given @[coordinate ring of the conic]cu:algebra:final-exam-prep:ring-theory:s9-1:df:multivariate is a quotient by $f=x^2+y^2-1$. Write $f$ as a polynomial in $x$ over $\C[y]$. If $f=uv$, then the @[leading coefficients]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree of $u$ and $v$ multiply to the leading coefficient $1$ of $f$. Both must therefore be @[units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit of $\C[y]$. A factor of degree zero in $x$ would itself be such a unit. By @[degree additivity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree the only possible nontrivial factorization has both factors of degree one in $x$.

Multiplying the two factors by inverse constant units if necessary, we may write them as $x+a(y)$ and $x+b(y)$. Indeed, if their leading coefficients are $c$ and $c^{-1}$, multiplying the first by $c^{-1}$ and the second by $c$ preserves their product and makes both monic. Now $(x+a)(x+b)=x^2+(a+b)x+ab$. Matching the $x$ coefficient gives $a+b=0$. Matching the @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions now gives

$$
-a(y)^2=y^2-1,\qquad a(y)^2=(1-y)(1+y).
$$

In $\C[y]$, the linear factors on the right have @[distinct roots]cu:algebra:final-exam-prep:ring-theory:s9-1:df:root-factorization $1$ and $-1$, and each occurs exactly once. In a square, every @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element occurs an even number of times by @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean. This contradiction proves that $f$ is irreducible.

### Why the quotient has no zero divisors

The @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms $\C[x,y]$ is a @[unique factorization domain]cu:algebra:final-exam-prep:ring-theory:s9-3:th:polynomial-ufd. In a @[UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, an @[irreducible element is prime]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-irreducible-prime. Thus if the product of two polynomials belongs to $(f)$, their product is divisible by $f$, and one factor must itself be divisible by $f$. Passing to residue classes, a zero product in the quotient must have a zero factor. The @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal is proper because $f$ is a nonunit, so the @[quotient is an integral domain]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests.
