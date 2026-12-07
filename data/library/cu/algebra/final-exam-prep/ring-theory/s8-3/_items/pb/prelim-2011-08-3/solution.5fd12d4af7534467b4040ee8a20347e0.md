### Use the norm to detect units

Write $s=\sqrt{pq}$. Its square is the product of two distinct primes, so $s$ is irrational and each element of $\Z[s]$ has unique coordinates $x+ys$. For the uniqueness, if $x+ys=x'+y's$ and $y\ne y'$, then $s=(x'-x)/(y-y')$ would be rational. But the prime exponent of $p$ in a rational square is even, whereas it is one in $pq$. Thus $y=y'$ and $x=x'$. Conjugation $x+ys\mapsto x-ys$ respects multiplication because both $s$ and $-s$ have square $pq$. The @[quadratic norm]cu:algebra:final-exam-prep:ring-theory:s7-1:th:quadratic-norm is their product,

$$
N(x+ys)=x^2-pqy^2.
$$

It is an integer, is nonzero for a nonzero element, and satisfies $N(\alpha\beta)=N(\alpha)N(\beta)$. A @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit has norm $\pm1$ since the integer norms of the element and its inverse multiply to $1$. Conversely $N(\alpha)=\pm1$ gives the inverse $\overline\alpha/N(\alpha)$ in the @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms.

### Prove that $p$ is irreducible

The integer $p$ has norm $p^2$ and hence is a nonunit. Suppose $p=\alpha\beta$ with both factors nonunits. Then $|N(\alpha)|$ and $|N(\beta)|$ are integers greater than one and their product is $p^2$. Since $p$ is a @[prime integer]cu:algebra:final-exam-prep:df:integer-prime, the only possibility is that both equal $p$. But an element of norm $\pm p$ would give

$$
x^2-pqy^2=\pm p,\qquad x^2\equiv\pm p\pmod q.
$$

Both @[congruences]cu:algebra:final-exam-prep:df:congruence are ruled out. Thus no such factorization exists, so $p$ is @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element.

### Find a product witnessing that $p$ is not prime

We have $p\mid s^2$ because $s^2=pq$. But $p\nmid s$: otherwise $s=p(x+ys)$ for integers $x,y$, and comparing the unique $s$-coefficients gives $1=py$, impossible. Thus $p$ divides $s\cdot s$ and divides neither factor. In a @[UFD every irreducible is prime]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-irreducible-prime. Our $p$ violates that implication, so $\Z[\sqrt{pq}]$ is not a @[UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition.
