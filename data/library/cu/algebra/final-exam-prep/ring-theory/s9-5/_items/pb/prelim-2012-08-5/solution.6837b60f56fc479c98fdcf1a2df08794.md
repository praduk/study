**Strategy.** Test one monic irreducible at a time in its quotient field and use the derivative to exclude repetitions.

**Work in the quotient by one irreducible.** Fix monic irreducible $P$ of degree $d$ and put $A=\F_q[T]/(P)$, $a=T\bmod P$. By @[the polynomial quotient theorem]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient and @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division, $A$ is a field of size $q^d$, and every element is a polynomial in $a$. The map $\sigma(z)=z^q$ is a field automorphism (iterate the characteristic-$p$ binomial identity $(u+v)^p=u^p+v^p$; injectivity plus finiteness gives bijectivity). It fixes every scalar in $\F_q$, since nonzero scalars satisfy $u^{q-1}=1$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

**Test divisibility.** The order of $\sigma$ is exactly $d$. Indeed $\sigma^d$ fixes $A$ because every nonzero element satisfies $u^{q^d-1}=1$. For $0<e<d$, if $\sigma^e$ fixed $A$, then $X^{q^e}-X$ would have $q^d$ roots in a field, impossible by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound. Now $P\mid T^{q^t}-T$ exactly when $\sigma^t(a)=a$. Fixing the generator $a$ and the scalars is equivalent to fixing all of $A$.

Thus divisibility is equivalent to $d\mid t$ by @[cyclic exponent arithmetic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents.

**Check multiplicities.** Finally the derivative of $T^{q^t}-T$ is $-1$, so no factor repeats by @cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative. Unique factorization and monicity give the asserted product.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Normal forms modulo a monic polynomial]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form
