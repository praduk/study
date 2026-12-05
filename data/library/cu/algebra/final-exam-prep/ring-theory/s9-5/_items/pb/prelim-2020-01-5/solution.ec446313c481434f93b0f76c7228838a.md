**Strategy.** Follow one root under the finite-field power map and compute its permutation sign on the product of root differences.

**Identify the fixed elements.** Write $q=|K|$, $d=\deg f$, and compute inside $A=K[x]/(f)$, a field with $q^d$ elements by @[the polynomial quotient theorem]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient and @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division. Let $u$ be the residue of $x$. The map $T(z)=z^q$ preserves sums and products: if the characteristic is $p$, the field $K$ is a finite vector space over its prime subfield, so $q=p^e$; apply the binomial identity $(a+b)^p=a^p+b^p$ repeatedly. It is injective and hence bijective.

Its fixed elements are exactly $K$: every nonzero element of $K$ satisfies $a^{q-1}=1$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, and $x^q-x$ has at most $q$ roots by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

**Find the cycle on the roots.** Since $T$ fixes coefficients, it permutes the roots of $f$ in $A$. The orbit of $u$ consists of $m\le d$ distinct roots. The monic product $\prod_{j=0}^{m-1}(x-T^j(u))$ is unchanged by $T$ on coefficients, so lies in $K[x]$. It vanishes at $u$; the evaluation kernel is exactly $(f)$ by definition of the quotient.

Hence $d\le m$. Thus $m=d$ and $T$ cycles all roots.

**Test the discriminant.** With the roots in orbit order, let $V$ be their product of pairwise differences (@cu:algebra:final-exam-prep:ring-theory:s9-5:rk:discriminant-sign). A $d$-cycle has sign $(-1)^{d-1}=-1$ by @cu:algebra:final-exam-prep:group-theory:s3-5:th:cycle-sign, so $T(V)=-V$. As the roots are distinct and the characteristic is odd, $-V\ne V$, hence $V\notin K$. If $\Delta$ were a square in $K$, dividing away the square of the leading-coefficient factor would give $V^2=c^2$ with $c\in K$, implying $V=\pm c$ in the domain $A$.

This contradiction completes the proof using arithmetic in one polynomial quotient.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Frobenius power identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers
