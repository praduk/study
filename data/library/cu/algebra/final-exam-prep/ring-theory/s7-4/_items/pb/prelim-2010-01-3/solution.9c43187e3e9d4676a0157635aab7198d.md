### Move the power identity into a prime quotient

Fix a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal $P$. We will use the @[maximal ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field. By that criterion it suffices to show that $R/P$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. Because $P$ is prime, the @[prime ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests already tells us that $D=R/P$ is an @[integral domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. In particular, we can cancel nonzero elements in $D$ even if we cannot do so in $R$.

Take a nonzero class $a=r+P$ in $D$. The hypothesis gives an exponent $n_r>1$ with $r^{n_r}=r$. The @[quotient map]cu:algebra:final-exam-prep:ring-theory:s7-3:df:quotient-ring respects products, so taking classes gives $a^{n_r}=a$. We only need one such exponent for the chosen representative.

### Construct the inverse

Rearrange the equality inside $D$:

$$
a(a^{n_r-1}-1)=0.
$$

The first factor is nonzero. Since $D$ has no @[zero divisors]cu:algebra:final-exam-prep:ring-theory:s7-1:df:zero-divisor, the second factor must vanish. Thus $a^{n_r-1}=1$. Now $a^{n_r-2}$ is an inverse of $a$ because its product with $a$ is $1$. This also handles $n_r=2$, when the proposed inverse is $a^0=1$. Every nonzero class has an inverse, so $D$ is a field. The quotient criterion gives the desired maximality of $P$.

Indeed, a strictly larger ideal $J\supsetneq P$ has a nonzero class in $J/P$. Multiplying that class by its inverse puts $1+P$ in $J/P$. Thus $1\in J$ and $J=R$, as maximality requires.
