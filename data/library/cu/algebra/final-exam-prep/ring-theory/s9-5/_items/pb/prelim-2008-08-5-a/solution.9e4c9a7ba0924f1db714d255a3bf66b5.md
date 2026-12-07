### A common root forces an identity of polynomials

The two polynomials $f(x)$ and $f(x+1)$ both vanish at $\alpha$, the second because $f(\alpha+1)=0$. Since $f$ is irreducible over $k$, its monic scalar multiple is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$. It divides every polynomial in $k[x]$ vanishing at $\alpha$. In particular, $f(x)\mid f(x+1)$. Substituting $x+1$ preserves degree and leading coefficient, so the quotient is the constant $1$. We have the identity $f(x+1)=f(x)$.

### Iterate the identity and determine the characteristic

Starting at $\alpha$ and using this identity successively gives roots $\alpha,\alpha+1,\alpha+2,\ldots$. If $k$ had characteristic zero, any two of these with indices $m>n$ would differ by the nonzero element $(m-n)1_k$. That would give infinitely many distinct roots of $f$, violating the @[degree bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound for a nonzero polynomial.

Thus the @[characteristic]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic is a positive integer $p$, the least positive integer with $p1_k=0$. It cannot be one since a field has $1\ne0$. If it were composite, say $p=ab$ with $1<a,b<p$, then $a1_k$ and $b1_k$ would both be nonzero by minimality, yet their product would be $p1_k=0$. A field has no zero divisors. Hence $p$ is prime.
