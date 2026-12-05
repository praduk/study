**Strategy.** Use finite dimension to turn multiplication by a nonzero element of the intermediate ring into a surjective linear map.

**Construct inverses in finite dimension.** Here $[E:F]$ means the dimension of $E$ as a vector space over $F$. Since $D$ is a ring containing $F$, it is an $F$-vector subspace: it is closed under addition and scalar multiplication. Its dimension is finite because $E$'s is finite. For any $0\ne d\in D$ the map $x\mapsto dx$ on $D$ is $F$-linear and injective, since the surrounding field is a domain.

On a finite-dimensional vector space an injective endomorphism is surjective (the images of a basis form an independent set of full size). Its image therefore contains $1$, giving an inverse for $d$ in $D$. This is precisely @[the field definition]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field.

**Give a counterexample.** For infinite dimension take $F=\Q$, $D=\Q[t]$, and $E=\Q(t)$ with $t$ an indeterminate. The powers $1,t,t^2,\ldots$ are linearly independent over $\Q$, while the nonzero nonunit $t$ has no inverse in the polynomial ring by @[the polynomial unit criterion]cu:algebra:final-exam-prep:ring-theory:s7-2:th:polynomial-units. See @[Field of fractions]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field.

**Definitions and results used** · @[Subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring · @[Cancellation in a ring]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite
