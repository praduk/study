### Shift the lowest power to zero

Elements of $R$ are finite sums of integer powers of $x$ with coefficients in $k$. Indeed, these sums form a @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms containing $k[x]$ and $x^{-1}$, and each summand can be built from those generators. For a nonzero element $f$, let $i=L(f)$ be its lowest exponent. Then $f=x^i A(x)$, where $A$ is an ordinary polynomial with nonzero @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions. Its highest exponent is $H(f)-i$, so

$$
N(f)=\deg A.
$$

For instance, $x^{-2}+x=x^{-2}(1+x^3)$ has width three. Shifting every exponent by the same integer leaves the width unchanged.

### Reduce Laurent division to polynomial division

Take a nonzero element $g=x^jB(x)$ in the same form. First suppose $f\ne0$. Since $k$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field, @[polynomial division]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division in $k[x]$ gives $A=BQ+T$ with $T=0$ or $\deg T<\deg B$. Multiply by $x^i$ and use $g=x^jB$ to obtain

$$
f=g\,(x^{i-j}Q)+x^i T.
$$

The shift $i-j$ in the quotient comes from $x^i BQ=(x^jB)x^{i-j}Q$. The same multiplication sends $T$ to $x^iT$. Both $x^{i-j}Q$ and $x^iT$ belong to $R$, even when the shifts are negative. If $T\ne0$, its lowest exponent is nonnegative, so the remainder satisfies

$$
N(x^iT)=N(T)=\deg T-L(T)\le\deg T<\deg B=N(g).
$$

If $T=0$, division is exact. For $f=0$ take both quotient and remainder zero. Finally $R$ is a @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring of the field $k(x)$, so it has no @[zero divisors]cu:algebra:final-exam-prep:ring-theory:s7-1:df:zero-divisor. These are exactly the required @[Euclidean domain conditions]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.
