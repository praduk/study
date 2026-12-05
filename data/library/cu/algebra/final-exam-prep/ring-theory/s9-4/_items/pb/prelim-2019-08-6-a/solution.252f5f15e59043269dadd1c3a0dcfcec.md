**1. Find a monic annihilator.** Since $(\alpha^2-2)^2=3$, the polynomial $f=x^4-4x^2+1$ vanishes at $\alpha$.

**2. Rule out linear and quadratic factors separately.** The @[rational-root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:rational-root leaves $\pm1$, both with value $-2$. By the @[primitive polynomial criterion]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility, the remaining possibility is a product of two monic integral quadratics. The zero cubic coefficient gives the form $(x^2+ax+b)(x^2-ax+d)$. Since $bd=1$, we have $b=d=1$ or $b=d=-1$.

**3. Finish the coefficient comparison.** Equating the $x^2$ coefficients gives $2b-a^2=-4$. Hence $a^2$ would be 6 or 2, neither an integer square. Thus $f$ is irreducible over $\mathbb Q$, so the @[minimal polynomial test]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test identifies the answer as $x^4-4x^2+1$.
