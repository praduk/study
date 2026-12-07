### (a) Check the ring and domain properties

The fractions $0/1$ and $1/1$ belong to $A$. If $a/b,c/d\in A$, their difference is $(ad-bc)/(bd)$ and their product is $ac/(bd)$. The prime $p$ divides neither $b$ nor $d$, so it does not divide $bd$. Both results are allowed fractions. Closure under differences and products, together with $1\in A$, proves $A$ is a @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring of $\Q$. Two nonzero elements in it have nonzero product in $\Q$ and hence in $A$, proving the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings assertion.

### (b) Separate the power of $p$ from an invertible factor

A fraction $a/b$ is a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit if $p\nmid a$, since $b/a\in A$. Conversely an inverse $c/d$ would give $ac=bd$, whose right side is @[prime to]cu:algebra:final-exam-prep:df:integer-gcd $p$, so $p\nmid a$. For $a\ne0$ write $a=p^e a'$ by taking out all powers of $p$ from the numerator. Then $e\ge0$, $p\nmid a'$, and $a/b=p^eu$ for the unit $u=a'/b$.

For uniqueness suppose $p^eu=p^fv$ for units $u,v$. If $e<f$, cancellation gives $u=p^{f-e}v$. Writing $v$ as a fraction with numerator and denominator prime to $p$ shows the right side has numerator divisible by $p$ and denominator prime to $p$. It cannot be a unit. The case $f<e$ fails for the same reason with $u,v$ exchanged. Hence $e=f$ and cancelling $p^e$ gives $u=v$.

### (c) Verify Euclidean division

Set $N(0)=0$ and $N(p^eu)=e$ for nonzero elements, which is well-defined by uniqueness. For a zero dividend and any nonzero divisor use quotient and remainder zero. Otherwise let the dividend be $p^e u$ and the divisor $p^f v$. When $e\ge f$, choose the quotient $p^{e-f}uv^{-1}\in A$ and remainder zero. When $e<f$, choose quotient zero, so the remainder is the dividend and its value $e$ is strictly smaller than $f$. In the first case multiplication checks the proposed quotient directly:

$$
(p^f v)(p^{e-f}uv^{-1})=p^{f+e-f}u=p^eu.
$$

This proves the required @[Euclidean division property]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data in all cases.
