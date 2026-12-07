### (a) Lift an invertible matrix one power of $p$ at a time

Take $A\in\GL_m(\Z/p^n\Z)$. To find a @[preimage]cu:algebra:final-exam-prep:df:maps-and-images, lift each entry to any @[residue]cu:algebra:final-exam-prep:df:congruence modulo $p^{n+1}$ and call the resulting matrix $B$. Reduction sends $B$ to $A$ by construction. We must check that $B$ itself is invertible.

The @[determinant formula]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace involves only sums and products, so $\det B$ reduces to $\det A$. An @[invertible matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-notation over $\Z/p^n\Z$ has @[unit determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:scalar-rings, meaning here that $p$ does not divide that determinant. Therefore $\det B$ also has nonzero reduction modulo $p$. It is a unit modulo $p^{n+1}$, which by the @[matrix invertibility criterion]cu:algebra:final-exam-prep:group-theory:s1-4:rk:early-matrix-lifts makes $B$ invertible. This supplies a lift for every $A$ and proves @[surjectivity]cu:algebra:final-exam-prep:df:surjective-map.

### (b) Identify the kernel and its multiplication

A matrix maps to $I$ precisely when it has the form $I+p^nB$ modulo $p^{n+1}$. This expression depends only on each entry of $B$ modulo $p$, and two such expressions are equal exactly when the entries of $B$ agree modulo $p$. All of them are invertible by part (a)'s determinant argument.

Multiplication makes the @[group law]cu:algebra:final-exam-prep:group-theory:s1-1:df:group in these coordinates explicit.

$$
(I+p^nB)(I+p^nC)=I+p^n(B+C)+p^{2n}BC.
$$

Since $n\ge1$, $2n\ge n+1$ and the last term vanishes modulo $p^{n+1}$. Thus $B\mapsto I+p^nB$ is a @[bijection]cu:algebra:final-exam-prep:df:map-properties that carries addition to multiplication. It is the required @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism from $M_m(\F_p)$ onto $\ker q$.

### (c) Count the invertible matrices modulo $p$

Over @[the field]cu:algebra:final-exam-prep:group-theory:s1-4:df:field $\F_p$, the columns must form an @[ordered basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:ordered-bases of $\F_p^m$. After choosing $j$ independent columns, their @[span]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-span has exactly $p^j$ elements, one for each choice of $j$ coefficients. Of the $p^m$ possible column vectors, exactly those outside the span preserve independence. This leaves $p^m-p^j$ choices. Multiplying as $j$ runs from $0$ to $m-1$ gives

$$
|\GL_m(\F_p)|=\prod_{j=0}^{m-1}(p^m-p^j).
$$

### (d) Count the lifts to modulus $p^n$

Each @[fiber]cu:algebra:final-exam-prep:group-theory:s3-1:df:group-kernel-image of the surjective reduction map is a @[coset of its kernel]cu:algebra:final-exam-prep:group-theory:s3-1:th:fiber-theorem. It has $p^{m^2}$ elements by (b), since a matrix $B$ has $m^2$ entries with $p$ choices each. Starting from modulus $p$, there are $n-1$ successive lifts before reaching modulus $p^n$. Writing $a_j=|\GL_m(\Z/p^j\Z)|$, we have $a_{j+1}=p^{m^2}a_j$ at each stage. Iterating gives $a_n=(p^{m^2})^{n-1}a_1$. Substituting the value of $a_1$ from (c) yields

$$
\boxed{|\GL_m(\Z/p^n\Z)|=p^{m^2(n-1)}\prod_{j=0}^{m-1}(p^m-p^j).}
$$

For $n=1$ the exponent on the first factor is zero, recovering (c).
