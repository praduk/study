### Test one irreducible factor in its own quotient field

Fix a @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree irreducible $P$ of degree $d$. Put $A=\F_q[T]/(P)$ and let $a$ be the class of $T$. Since $P$ is irreducible, $A$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient. It has $q^d$ elements because @[division with remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form gives one representative of degree below $d$ for each class. Passing to this quotient makes the @[divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility question an equality:

$$
P\mid T^{q^t}-T \quad\Longleftrightarrow\quad a^{q^t}=a.
$$

### Determine when the power map fixes $a$

On $A$ define $\sigma(z)=z^q$. Since $q$ is a power of the characteristic, the @[Frobenius identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers gives additivity. Multiplicativity follows directly from @[commutativity]cu:algebra:final-exam-prep:ring-theory:s7-1:df:commutative-ring. If $\sigma(z)=\sigma(w)$, then $(z-w)^q=0$, which in a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field implies $z=w$. Thus $\sigma$ is @[injective]cu:algebra:final-exam-prep:df:injective-map and, on the finite set $A$, @[bijective]cu:algebra:final-exam-prep:df:map-properties. Also $\sigma$ fixes the coefficient field $\F_q$: for $c\ne0$ in it, @[Lagrange's theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange in the @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group of size $q-1$ gives $c^{q-1}=1$, and zero is fixed too.

After $e$ iterations, $\sigma^e(z)=z^{q^e}$. In $A^\times$, Lagrange gives $z^{q^d-1}=1$, so $\sigma^d$ fixes all elements, including zero. No smaller positive $e<d$ works: if it did, every one of the $q^d$ elements would be a root of $X^{q^e}-X$, whose degree $q^e$ is smaller than $q^d$, violating the @[root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound. Thus the order of $\sigma$ is exactly $d$.

Every element of $A$ is a @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions in $a$ with coefficients in $\F_q$. Since $\sigma^t$ already fixes these coefficients, it fixes $a$ exactly when it fixes all of $A$. By the @[order criterion for powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents, this happens precisely when $d\mid t$. Explicitly, write $t=kd+r$ with $0\le r<d$. Since $\sigma^d$ is the identity, $\sigma^t=\sigma^r$. This can be the identity only for $r=0$, by the minimality of $d$ just proved. This proves that the irreducible divisors are exactly the ones in the question.

### Check that every such factor occurs only once

The @[formal derivative]cu:algebra:final-exam-prep:ring-theory:s9-4:df:polynomial-derivative of $T^{q^t}-T$ is $-1$, since $p\mid q^t$. If any factor $P$ occurred twice, differentiating $P^2H$ by the product rule would leave a multiple of $P$, which could not equal $-1$. Therefore no @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element repeats. By @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean the polynomial is the indicated product up to a nonzero scalar, and the scalar is $1$ since all polynomials involved are monic.
