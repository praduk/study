### Reduce a possible factorization to two integer quadratics

For any real number $r$, $r^4+3r^2+1\ge1$. Thus $g$ has no real root and in particular no rational root. The @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem rules out a @[linear factor]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree over $\Q$. A @[reducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element quartic with no linear factor must @[split]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions as two quadratics, since these are the only remaining positive degrees that add to four.

The polynomial is monic with integer coefficients. By @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility a factorization over $\Q$ would give one over $\Z$. The integer leading coefficients of the two factors would multiply to $1$, so after changing both signs if necessary we can take them monic.

### Compare two coefficients

Write the factors $(x^2+ax+b)(x^2+cx+d)$ with $a,b,c,d\in\Z$. The $x^3$ coefficient is $a+c=0$, so $c=-a$. The @[constant coefficient]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is $bd=1$, so $b=d=1$ or $b=d=-1$. Now the coefficient of $x^2$ in the product would be

$$
b+ac+d=2b-a^2\le2.
$$

The three contributions to $x^2$ come from multiplying $x^2$ by $d$, $ax$ by $cx$, and $b$ by $x^2$. Substituting $b=d$ and $c=-a$ gives the middle expression. The bound uses $b\le1$ and $a^2\ge0$.

In $g$ this coefficient is $3$. Hence neither choice of constant terms can work, and $g$ is irreducible over $\Q$.
