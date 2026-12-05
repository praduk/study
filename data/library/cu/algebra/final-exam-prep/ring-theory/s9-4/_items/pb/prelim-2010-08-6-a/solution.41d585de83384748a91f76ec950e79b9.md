**1. Eliminate linear factors.** We have $f(0)=f(1)=1$ in $\mathbb F_2$. By the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem, $f$ has no linear factor. A reducible quartic with no linear factor would split into two irreducible quadratics, since positive factor degrees add to four.

**2. List the possible quadratic divisors.** A monic quadratic with no root in $\mathbb F_2$ must have constant term one (test zero). Writing it $x^2+ax+1$ and testing one gives $a=1$. Thus $h=x^2+x+1$ is the only candidate by the @[low-degree root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small.

**3. Compute one remainder.** Modulo $h$ we have $x^2=x+1$, $x^3=1$ and $x^4=x$. Therefore $f=x^4+x^3+1\equiv x\pmod h$. The nonzero remainder rules out $h$ by @[polynomial division]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division, exhausting the possible factor degrees.
