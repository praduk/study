### Find an annihilating polynomial

Set $\alpha=\sqrt{2+\sqrt2}$. Squaring once gives $\alpha^2=2+\sqrt2$. Isolate the remaining radical before squaring again. This gives

$$
\alpha^4-4\alpha^2+4=(\alpha^2-2)^2=2
\quad\Longrightarrow\quad
\alpha^4-4\alpha^2+2=0.
$$

Thus $f(x)=x^4-4x^2+2$ vanishes at $\alpha$. Squaring establishes this identity but leaves open whether a smaller-degree polynomial could also vanish there.

### Verify minimality over $\Q$

The @[leading coefficient]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree of $f$ is $1$. All four lower coefficients, $0,-4,0,2$, are divisible by two, and the @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $2$ is not divisible by four. These are exactly the hypotheses of @[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at the prime $2$, so $f$ is @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element over $\Q$.

The @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$ divides every polynomial in $\Q[x]$ vanishing at $\alpha$. Since it has positive degree and divides the irreducible $f$, it equals $f$ up to a constant. Both polynomials are monic, so the answer is $\boxed{x^4-4x^2+2}$.
