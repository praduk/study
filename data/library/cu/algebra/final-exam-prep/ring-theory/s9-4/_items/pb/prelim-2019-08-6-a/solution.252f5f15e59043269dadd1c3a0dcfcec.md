### Eliminate the radicals

From $\alpha^2=2+\sqrt3$ we get $(\alpha^2-2)^2=3$. Expanding and subtracting three gives $\alpha^4-4\alpha^2+1=0$. Thus $f(x)=x^4-4x^2+1$ is a @[monic polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree vanishing at $\alpha$. To establish that it is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test we need to prove @[irreducibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element.

### Rule out linear factors and then quadratic factors

Since $f$ is monic with @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $1$, the @[rational-root theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:rational-root leaves only $1$ and $-1$. Both give the value $-2$, so neither is a root. The only remaining possible nontrivial factor degrees are $2+2$. By @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility a monic integer polynomial that factors over $\Q$ factors into monic integer polynomials. Write the proposed factorization as

$$
(x^2+ax+b)(x^2+cx+d),\qquad a,b,c,d\in\Z.
$$

The missing $x^3$ term gives $a+c=0$. The constant term gives $bd=1$, hence $b=d=1$ or $b=d=-1$. Comparing $x^2$ coefficients now yields $-4=b+d+ac=2b-a^2$. The terms contributing to $x^2$ are $b x^2$, $(ax)(cx)$, and $d x^2$. Solving $-4=2b-a^2$ gives $a^2=2b+4$. For $b=1$ this requires $a^2=6$, strictly between $4$ and $9$. For $b=-1$ it requires $a^2=2$, strictly between $1$ and $4$. Neither is an integer square.

Thus $f$ is irreducible. The @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:df:minimal-polynomial divides $f$ and is monic and nonconstant, so it equals $\boxed{x^4-4x^2+1}$.

The resulting monic quartic is a @[reciprocal polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree because its coefficients read the same in reverse order.
