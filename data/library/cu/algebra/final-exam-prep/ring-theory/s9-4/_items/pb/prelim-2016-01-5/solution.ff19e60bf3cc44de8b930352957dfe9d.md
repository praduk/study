### List the quartics with no linear factors

The only nonzero coefficient in $\F_2$ is $1$, so every @[quartic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree over this @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field is monic. Write it as $P=x^4+ax^3+bx^2+cx+d$. By the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem, avoiding a factor $x$ forces $P(0)=d=1$. Avoiding a factor $x+1$ forces $P(1)=a+b+c=1$, since the leading and constant ones cancel. Thus either exactly one of $a,b,c$ is $1$, or all three are $1$. The four candidates are

$$
\begin{gathered}
x^4+x^3+1,\qquad x^4+x^2+1,\qquad x^4+x+1,\\
x^4+x^3+x^2+x+1.
\end{gathered}
$$

### Determine which candidate has a quadratic factor

If a quartic with no linear divisor is reducible, both factors must have degree two. Each must itself be irreducible, or it would give a linear factor. An irreducible quadratic over $\F_2$ must have @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $1$, so write it $x^2+ux+1$. Its value at $1$ is $u$, so avoiding this last possible root forces $u=1$. Conversely $x^2+x+1$ has neither root and is @[irreducible by the quadratic test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small.

The only possible reducible candidate is therefore

$$
(x^2+x+1)^2=x^4+x^2+1,
$$

where the cross terms vanish in @[characteristic two]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic. Removing it leaves precisely the three @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element

$$
\boxed{x^4+x+1,\qquad x^4+x^3+1,\qquad x^4+x^3+x^2+x+1.}
$$
