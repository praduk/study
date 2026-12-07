### Finite dimension turns cancellation into inverses

To prove $A$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field, fix $0\ne a\in A$ and seek $b\in A$ with $ab=1$. Consider multiplication by $a$ as a map $T_a:A\to A$. Distributivity gives additivity, and $a(cb)=c(ab)$ for $c\in F$, so it is an $F$-linear map. Its kernel is zero: $ab=0$ forces $b=0$ because $A$ is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite.

Now use finite dimension. By @[rank–nullity]cu:algebra:final-exam-prep:group-theory:s1-4:th:dimension-and-rank, the image has dimension $\dim_F A-0=\dim_F A$. A subspace of a finite-dimensional space having the full dimension is the entire space. In particular $1$ belongs to the image, so $T_a(b)=ab=1$ for some $b\in A$. This supplies the required inverse for every nonzero $a$.

### An infinite-dimensional counterexample

Take $A=F[x]$. It contains the constants $F$, and the monomials $1,x,x^2,\ldots$ form an infinite basis because polynomial coefficients are unique. It is an integral domain by @[degree additivity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree. Multiplication by $x$ is injective, but every polynomial in its image has constant term zero. In particular $1$ has no preimage, so $x$ has no inverse and $F[x]$ is not a field.
