### Find the map that fixes precisely the base field

Let $q=|K|$, $d=\deg f$, and let $a$ denote the leading coefficient of $f$. Work in the @[quotient field by an irreducible polynomial]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient $L=K[x]/(f)$, and write $u$ for the class of $x$. This field has $q^d$ elements, one for each polynomial remainder of degree below $d$ by @[division]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division. The base field $K$ embeds as the constant classes: no nonzero constant is divisible by $f$.

Let $\sigma(z)=z^q$ on $L$. The @[size of a finite field]cu:algebra:final-exam-prep:group-theory:s1-4:th:finite-field-order is a power of its characteristic, so the @[Frobenius identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers gives additivity. This map also preserves multiplication and has zero kernel, hence is injective and bijective by finiteness. Its fixed elements are exactly $K$. Indeed, every nonzero $c\in K$ satisfies $c^{q-1}=1$ by @[Lagrange's theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, and zero is fixed as well. The equation $z^q=z$ has @[at most its degree in distinct roots]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound. Its degree is $q$, so these exhaust them.

### Show that the roots form a single cycle of even length

Start with $u$ and repeatedly apply $\sigma$. Since $\sigma$ is a permutation of a finite field, this gives a cycle of distinct elements $u,\sigma(u),\ldots,\sigma^{m-1}(u)$ before returning to $u$. All are roots of $f$: applying $\sigma$ to $f(u)=0$ sends $u$ to $\sigma(u)$ and fixes each coefficient. Hence $m\le d$.

The monic product of $x-r$ over these $m$ roots is unchanged when $\sigma$ acts on the coefficients, since it simply cycles the factors. Its coefficients therefore lie in $K$. The product vanishes at $u$, so it belongs to the kernel of evaluation $K[x]\to L$, namely $(f)$ by the definition of $u$. It is a nonzero multiple of $f$, forcing $m\ge d$. Thus $m=d$. We have found all $d$ roots, they are distinct, and $\sigma$ permutes them as one $d$-cycle.

### Determine whether the discriminant has a square root in $K$

List the roots in cycle order as $r_1,\ldots,r_d$ and put $V=\prod_{i<j}(r_i-r_j)$. Distinctness makes $V\ne0$. Swapping two roots changes the sign of this @[product of differences]cu:algebra:final-exam-prep:ring-theory:s9-5:rk:discriminant-sign. A $d$-cycle has @[sign]cu:algebra:final-exam-prep:group-theory:s3-5:th:cycle-sign $(-1)^{d-1}=-1$ since $d$ is even. It follows that $\sigma(V)=-V$. Because the characteristic is odd, $-V\ne V$. Thus $V$ is outside the fixed field $K$.

The discriminant is $\Delta=a^{2d-2}V^2$. If $\Delta=b^2$ for some $b\in K$, then $(b/a^{d-1})^2=V^2$. Factoring this difference of squares in the field $L$ gives $V=b/a^{d-1}$ or $V=-b/a^{d-1}$. Either choice puts $V$ in $K$, a contradiction. Thus $\Delta$ is not a square in $K$.
