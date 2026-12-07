### Count the irreducibles that can contribute at degree six

Let $N_d$ count @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element of degree $d$ over $\F_7$. The @[monic factorization count]cu:algebra:final-exam-prep:ring-theory:s9-3:rk:monic-count says

$$
7^m=\sum_{d\mid m}dN_d.
$$

Here is how the divisors enter. There are $7^m$ monic @[polynomials]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions of degree $m$. By @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean, we can specify each one by choosing the multiplicity of each monic irreducible. An irreducible of degree $d$ contributes the series $1+t^d+t^{2d}+\cdots$ recording its possible total degrees. Thus

$$
A(t)=\sum_{m\ge0}7^m t^m=\prod_{d\ge1}(1-t^d)^{-N_d}.
$$

This is an equality coefficient by coefficient, since larger degrees cannot contribute to a smaller one. Apply the product rule and divide by $A(t)$ so that the undifferentiated factors cancel. From the two expressions for $A$ we obtain

$$
\frac{tA'(t)}{A(t)}
=\frac{7t}{1-7t}
=\sum_{d\ge1}dN_d(t^d+t^{2d}+t^{3d}+\cdots).
$$

For the left side, the geometric series gives $A(t)=(1-7t)^{-1}$, so $A'(t)=7(1-7t)^{-2}$ and $tA'(t)/A(t)=7t/(1-7t)$. For the factor $F_d=(1-t^d)^{-N_d}$ on the right,

$$
t\frac{F_d'}{F_d}=dN_d\frac{t^d}{1-t^d}.
$$

Expanding the last fraction produces one term in every positive degree divisible by $d$.

The coefficient of $t^m$ on the left-hand geometric series is $7^m$. The term indexed by $d$ on the right contributes $dN_d$ exactly when $d$ divides $m$. This proves the count we need.

### Compute the four contributions

For $m=1$, $N_1=7$. The only proper divisor of either $2$ or $3$ is $1$, so $2N_2=7^2-7=42$ and $3N_3=7^3-7=336$. At $m=6$ we must subtract precisely these three lower-degree contributions. Thus

$$
6N_6=7^6-7-42-336=117264,\qquad \boxed{N_6=19544}.
$$
