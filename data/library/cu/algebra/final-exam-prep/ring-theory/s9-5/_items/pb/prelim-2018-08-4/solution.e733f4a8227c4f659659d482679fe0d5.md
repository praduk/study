**Strategy.** Separate the two factors using their coordinate idempotents and determine the possible images of a quadratic generator.

**(a)** In a field $e^2=e$ implies $e=0$ or $1$. The two nontrivial idempotents in the product are therefore $(1,0),(0,1)$. An automorphism preserves them individually, as their generated ideals have different sizes $5,25$ (@[the ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal). It restricts to an automorphism of each factor. On $\F_5$ the map fixes $1$ and hence is the identity. In $\F_{25}$ choose $u\notin\F_5$. The $25$ elements $a+bu$ for $a,b\in\F_5$ are distinct and exhaust the field.

Thus $u$ satisfies a monic quadratic over $\F_5$ (write $u^2$ in this form); an automorphism is determined by $u$ and has at most two images by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound. The map $z\mapsto z^5$ is multiplicative and additive by the binomial theorem in characteristic five. Injectivity in a field and finiteness make it an automorphism. It is not the identity since $x^5-x$ has at most five roots.

Together with the identity this gives exactly two choices.

**(b)** $x^3+3=(x-3)(x^2+3x+4)$ over $\F_5$. The quadratic's discriminant is $3$ modulo $5$, a nonsquare, so it is irreducible by completing the square (@[the degree-two-or-three root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small). By @cu:algebra:final-exam-prep:ring-theory:s7-6:th:crt and @[the polynomial quotient theorem]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient the source is the product of $\F_5$ and the 25-element quadratic quotient. To identify that quotient directly with the specified $\F_{25}$, take a generator $g$ of the cyclic group of order $24$ by @[cyclicity of finite multiplicative groups]cu:algebra:final-exam-prep:ring-theory:s9-5:th:finite-field-units.

Its subgroup of order four is $\F_5^\times$ by @[subgroups of cyclic groups]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups; all elements there are powers of $g^6$ and hence squares in $\F_{25}$. Choose $s^2=3$ there. Then $(-3+s)/2$ is a root of the quadratic and lies outside $\F_5$. Evaluation maps the quotient isomorphically to $\F_{25}$ since its $25$ linear residues have distinct values. With one isomorphism $\psi$ obtained, every other is uniquely $\sigma\circ\psi$ for an automorphism $\sigma$ of its target.

Part (a) now gives two.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Idempotent]cu:algebra:final-exam-prep:ring-theory:s7-1:df:idempotent · @[Direct product of rings]cu:algebra:final-exam-prep:ring-theory:s7-1:df:product-ring · @[Ring isomorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ring-isomorphism
