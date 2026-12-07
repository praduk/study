### (a) Check irreducibility of the cubic

A @[reducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element cubic over a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field has a factor of degree one and hence a root in that field by the @[low-degree root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small. The @[rational-root theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:rational-root says that a rational root of this @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree integer polynomial must be an integer dividing its @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $-1$. The candidates are therefore $1$ and $-1$. Evaluating gives

$$
f(1)=1+1-2-1=-1,\qquad f(-1)=-1+1+2-1=1.
$$

Neither candidate is a root, so $f$ is irreducible in $\Q[x]$.

### (b) Exhibit the quotient

@[Substitution]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism gives

$$
\begin{aligned}
f(x^2-2)
&=(x^2-2)^3+(x^2-2)^2-2(x^2-2)-1\\
&=x^6-5x^4+6x^2-1.
\end{aligned}
$$

The coefficient of $x^4$ in the expansion is $-6+1=-5$. The coefficient of $x^2$ is $12-4-2=6$, and the constant is $-8+4+4-1=-1$.

The result has only even powers. To produce it as a product, split $f(x)$ into its odd part $A=x^3-2x$ and even part $B=x^2-1$. Then $A^2=x^6-4x^4+4x^2$ and $B^2=x^4-2x^2+1$. Their difference is the polynomial just computed. Consequently

$$
f(x^2-2)=(A+B)(A-B)=f(x)(x^3-x^2-2x+1).
$$

The second factor is the desired quotient in $\Q[x]$.
