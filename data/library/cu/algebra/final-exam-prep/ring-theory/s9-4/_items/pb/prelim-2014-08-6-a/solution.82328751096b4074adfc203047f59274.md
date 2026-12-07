### Find a polynomial that vanishes at the radical

From $\alpha=\sqrt{4+3\sqrt2}$ we get $\alpha^2-4=3\sqrt2$. Squaring again eliminates the remaining square root:

$$
\alpha^4-8\alpha^2+16=(3\sqrt2)^2=18
\quad\Longrightarrow\quad
\alpha^4-8\alpha^2-2=0.
$$

Thus $f(x)=x^4-8x^2-2$ is a @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree rational polynomial with $f(\alpha)=0$. Squaring can introduce extra roots, so this computation alone does not determine the least possible degree.

### Prove the candidate has least degree

Use @[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein with the prime $2$. The leading coefficient is $1$. Every other coefficient, including the two zero coefficients of the odd powers, is divisible by two. The @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $-2$ is not divisible by four. Hence $f$ is @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element over $\Q$.

The @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$ is monic and divides every rational polynomial that vanishes at $\alpha$. Here it divides the irreducible $f$, so it must equal $f$ itself. The answer is $\boxed{x^4-8x^2-2}$.
