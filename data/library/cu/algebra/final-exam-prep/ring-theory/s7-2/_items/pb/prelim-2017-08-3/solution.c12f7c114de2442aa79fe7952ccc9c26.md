**Strategy.** Turn multiplication by a nonzero element into a linear map and solve for the preimage of one.

**Use finite dimension.** For each $0\ne a\in A$, the map $T(b)=ab$ is $F$-linear and injective by cancellation in a domain (@[cancellation]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite). In finite dimension an injective endomorphism is onto: the image of a basis is an independent set of the full dimension, hence a basis (@[extension of an independent family to a basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:basis-extension).

In particular $1=T(b)$ for some $b$, so $a$ is invertible. Thus $A$ is a field.

**Give an infinite-dimensional counterexample.** In contrast $F[x]$ is a domain with infinite basis $1,x,x^2,\ldots$. Its element $x$ has no inverse since degrees of nonzero products add by @cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree.

**Definitions and results used** · @[Field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field · @[Units of a polynomial ring over a domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:polynomial-units
