### Why the gcd still works over the algebraic closure

Take $g$ to be the @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree @[greatest common divisor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:ring-gcd of $f$ and $f'$ in $K[x]$. When we factor into linear terms in $\overline K[x]$, the same @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is still a gcd. Indeed, $g$ divides $f$ and $f'$ there because it already divides them in $K[x]$. Conversely, @[Bézout's identity]cu:algebra:final-exam-prep:ring-theory:s8-1:th:euclidean-gcd gives $g=uf+vf'$ for $u,v\in K[x]$. Every common divisor in the larger @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms divides the right-hand side and therefore divides $g$. This lets us read the powers of individual linear factors from $g$.

### Trace the multiplicity of a single root

Let $\alpha\in\overline K$ be a root of $f$ of @[multiplicity]cu:algebra:final-exam-prep:ring-theory:s9-5:df:multiplicity $m\ge1$. Write $f=(x-\alpha)^m h$ with $h(\alpha)\ne0$. The @[product rule]cu:algebra:final-exam-prep:ring-theory:s9-4:df:polynomial-derivative gives

$$
f'=(x-\alpha)^{m-1}\bigl(mh+(x-\alpha)h'\bigr).
$$

The two terms from the product rule are $m(x-\alpha)^{m-1}h$ and $(x-\alpha)^m h'$. Both contain the displayed factor $(x-\alpha)^{m-1}$. At $\alpha$, the factor in parentheses has value $m h(\alpha)$. This is nonzero: $m$ is a positive integer and the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field has @[characteristic zero]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic. Hence exactly $m-1$ powers of $x-\alpha$ divide $f'$. This includes the case $m=1$, when $f'(\alpha)\ne0$.

The exponent of $x-\alpha$ in a @[gcd]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-gcd is the smaller of its two exponents, since this is the largest power dividing both polynomials. Thus $g$ contains exactly $m-1$ copies, and $F=f/g$ contains exactly $m-(m-1)=1$ copy. Every zero of $f$ therefore survives in $F$ as a simple zero. Conversely, $f=gF$, so any zero of $F$ is already a zero of $f$. This proves both assertions.
