### Construct a polynomial that misses every possible root

**True.** Suppose a field $F$ were finite and algebraically closed. The definition of @[algebraic closure]cu:algebra:final-exam-prep:ring-theory:s9-5:df:algebraic-closure requires every nonconstant @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions over $F$ to have a root in $F$. Because we are assuming $F$ finite, the following product has finitely many factors and is an actual polynomial in $F[T]$:

$$
h(T)=\prod_{a\in F}(T-a).
$$

It is @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree of degree $|F|>0$. At any $b\in F$ the factor indexed by $a=b$ becomes $b-b=0$, so $h(b)=0$.

Now add one. The polynomial $h(T)+1$ still has degree $|F|$ because its leading term is unchanged. But its value at **every** $b\in F$ is $1$, which is nonzero in a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. This provides a nonconstant polynomial over $F$ having no root in $F$, contradicting algebraic closedness. Thus every algebraically closed field is infinite.
