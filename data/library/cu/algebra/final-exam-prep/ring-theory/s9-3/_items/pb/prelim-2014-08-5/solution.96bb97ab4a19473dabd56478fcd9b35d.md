### Count monic polynomials by their irreducible factors

Write $I_d$ for the number of @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element of degree $d$ in $\F_3[x]$. There are $3^m$ monic @[polynomials]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions of degree $m$, because each of the $m$ coefficients below the leading one has three choices. We can count the same objects using @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean. An individual monic irreducible of degree $d$ can occur zero, one, two, or more times. Record these choices by $1+t^d+t^{2d}+\cdots$. Multiplying these series adds the degrees of the chosen factors. Hence the coefficient of $t^m$ counts every monic polynomial of degree $m$ exactly once.

This gives the @[monic factorization identity]cu:algebra:final-exam-prep:ring-theory:s9-3:rk:monic-count

$$
A(t)=\frac{1}{1-3t}=\prod_{d\ge1}(1-t^d)^{-I_d}.
$$

The calculation is in @[formal power series]cu:algebra:final-exam-prep:ring-theory:s7-2:df:series-definitions over $\Q$, so the coefficients are ordinary counts. To compute through degree $m$ we need only the factors with $d\le m$. Differentiate the product and divide by $A$. In each product-rule term the undifferentiated factors cancel. Multiplying by $t$ gives

$$
\frac{3t}{1-3t}=\frac{tA'}{A}=\sum_{d\ge1}dI_d\,\frac{t^d}{1-t^d}.
$$

To see the contribution of one degree $d$, put $F_d=(1-t^d)^{-I_d}$. The chain rule gives

$$
F_d'=dI_d t^{d-1}(1-t^d)^{-I_d-1},
\qquad
t\frac{F_d'}{F_d}=dI_d\frac{t^d}{1-t^d}.
$$

Thus the factor $d$ comes from differentiating $t^d$, and $I_d$ counts the different irreducibles of that degree.

The last fraction expands as $t^d+t^{2d}+\cdots$. It contributes to $t^m$ exactly when $d\mid m$, so $3^m=\sum_{d\mid m}dI_d$.

### Subtract the contributions from degrees one, two and three

For $m=1$, the relation gives $I_1=3$. For $m=2$ and $3$, it gives $2I_2=9-3=6$ and $3I_3=27-3=24$. The divisors of six are $1,2,3,6$, so

$$
6I_6=3^6-I_1-2I_2-3I_3=729-3-6-24=696.
$$

Dividing by six gives $\boxed{I_6=116}$.
