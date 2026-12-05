**Strategy.** Factor all three moduli over the ground field and compare the resulting quotient rings.

**(a)** In $\F_3$ the squares are $0,1$. Neither $x^2+1$ nor $(x+1)^2+1=x^2+2x+2$ has a root. They are irreducible quadratics by @[the degree-two-or-three root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small and give fields by @[the polynomial quotient theorem]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient. Each has nine elements, the unique remainders $a+bx$ by @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division. The middle polynomial is $(x-1)(x+1)$, so evaluation at $1,-1$ gives the ring $\F_3\times\F_3$ by @cu:algebra:final-exam-prep:ring-theory:s7-6:th:crt.

**(b)** Write $u$ for the class of $x$ in the first field, $v$ for that in the third. Substitution $u\mapsto v+1$ defines a homomorphism fixing $\F_3$, since $(v+1)^2+1=0$. Its inverse is $v\mapsto u-1$. The middle ring has nonzero zero divisors $(1,0)$ and $(0,1)$ and cannot be isomorphic to a field (@[the domain axioms]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings).

**Definitions and results used** · @[Decomposition of a polynomial quotient]cu:algebra:final-exam-prep:ring-theory:s9-5:th:polynomial-primary-factors
