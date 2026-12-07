### Use the coefficient $t$ as an Eisenstein prime

Treat $x$ as the polynomial variable and $t$ as an element of the coefficient ring $A=\F_p[t]$. This distinction lets us test divisibility before passing to the @[fraction field]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field $F=\F_p(t)$. The ring $A$ is a @[unique factorization domain]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean because $\F_p$ is a field. Setting $t=0$ identifies $A/(t)$ with $\F_p$, so $(t)$ is a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests.

For $f(x)=x^p-t$, the leading coefficient is $1$, which is outside $(t)$. Every coefficient below it belongs to $(t)$: the constant is $-t$, and all intermediate coefficients are zero. The constant term is outside $(t)^2=(t^2)$ because a polynomial of degree one in $t$ cannot be a multiple of $t^2$. Hence @[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein proves $f$ irreducible in $A[x]$.

### Pass to rational-function coefficients

The coefficients of a monic polynomial have no nonunit common divisor, since such a divisor would have to divide $1$. Therefore $f$ is primitive. For a primitive polynomial over a UFD, @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility transfers irreducibility to the fraction field. We conclude that $x^p-t$ is irreducible in $\F_p(t)[x]$.
