### Rule out the linear factors

In $\F_2$ the only possible roots are $0$ and $1$. We have $f(0)=1$ and $f(1)=1+1+1=1$. The @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem therefore excludes all @[linear factors]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree. A nontrivial factorization of a quartic must have degrees $1+3$ or $2+2$. Only the latter can remain, and its quadratic factors must both be @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element, since a reducible quadratic would give a linear divisor of $f$.

### Test the only irreducible quadratic

Every quadratic over $\F_2$ has leading coefficient one. To avoid a root at zero it must be $h=x^2+ax+1$. Now $h(1)=a$, so avoiding a root at one forces $a=1$. By the @[quadratic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small, $x^2+x+1$ is indeed irreducible.

Modulo $h$ we have $x^2=x+1$ because $-1=1$ in $\F_2$. Multiplying successively by $x$ gives $x^3=x^2+x=1$ and $x^4=x$. To test whether $h$ divides $f$, replace each power in $x^4+x^3+1$ by its remainder. This gives

$$
f(x)\equiv x+1+1=x\pmod h.
$$

This is a nonzero @[remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division of degree below two, so $h$ does not divide $f$. Both possible factorization patterns have been excluded. Thus $f$ is irreducible.
