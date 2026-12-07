### Construct a subring whose nonconstant elements start at degree two

Consider $R=\Q[x^2,x^3]\subseteq\Q[x]$, the @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring generated over $\Q$ by $x^2$ and $x^3$. Any product of the generating @[monomials]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions has exponent $2i+3j$ with $i,j\ge0$, which never equals $1$. Thus a polynomial in $R$ has zero coefficient of $x$. In particular, every nonconstant member has degree at least two.

For instance $x^4=(x^2)^2$ and $x^5=x^2x^3$ do belong to $R$. In contrast $x$ cannot be obtained by adding such products: addition can cancel terms already present, but cannot create a coefficient at an exponent absent from every summand.

The @[units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit are exactly the nonzero rational constants. Such constants have their inverses in $R$, while a product involving a nonconstant polynomial cannot equal $1$, by @[degree additivity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree over $\Q$.

### Give two factorizations into irreducibles

The elements $x^2$ and $x^3$ are nonzero nonunits. If either were a product of two nonunits, both factors would have degree at least two, giving a product of degree at least four. This proves both are @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element. They are not @[associates]cu:algebra:final-exam-prep:ring-theory:s8-1:df:associates, since multiplying by a unit, a nonzero rational constant, does not change degree.

But $x^6$ has the two factorizations

$$
x^6=(x^2)(x^2)(x^2)=(x^3)(x^3).
$$

They even have different numbers of irreducible factors, so reordering and multiplying by units cannot identify them. This violates @[uniqueness of factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, disproving the assertion.
