### (a) Characterize the roots by their exact order

Let $z$ be a root in an algebraic closure of $\F_p$. Then $z^{2^{k-1}}=-1$. Because $p$ is odd we have $-1\ne1$, but squaring gives $z^{2^k}=1$. By the @[order criterion for powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents, the order of $z$ divides $2^k$ and does not divide $2^{k-1}$. Every proper divisor of $2^k$ divides $2^{k-1}$, so the order must be exactly $2^k$. This is what it means to be a primitive $2^k$th root of unity.

Conversely, suppose $z$ has order $2^k$. Then $w=z^{2^{k-1}}$ has $w^2=1$ but $w\ne1$ by the same order criterion. Since $(w-1)(w+1)=0$ in a field, $w=-1$. Hence $z^{2^{k-1}}+1=0$. Both directions include $k=1$, when the polynomial is $x+1$.

### (b) Decide whether the roots occur in the ground field

A quadratic over a field is reducible precisely when it has a root in that field by the @[quadratic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small. Part (a) with $k=2$ says that a root of $x^2+1$ is precisely an element of order four. The group $\F_p^\times$ is @[cyclic]cu:algebra:final-exam-prep:ring-theory:s9-5:th:finite-field-units of order $p-1$. If $4\mid p-1$ and $g$ generates this group, then $g^{(p-1)/4}$ has order four by the @[order of a power]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders. Conversely an element of order four generates a subgroup of size four, forcing $4\mid p-1$ by @[Lagrange's theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

Thus the polynomial is reducible when $p\equiv1\bmod4$. The only other residue modulo four for an odd prime is three, proving that it is irreducible exactly when $\boxed{p\equiv3\bmod4}$.
