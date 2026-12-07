### Why the roots come in reciprocal pairs

By @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility the @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree $f$ is irreducible over $\Q$, so it is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$. The polynomial $f(x^2)$ also vanishes at $\alpha$ because $f(\alpha^2)=0$. Therefore $f(x)\mid f(x^2)$. In particular, *every* root $z$ of $f$ has $z^2$ as a root: evaluate the @[divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility identity at $z$.

The sequence $\alpha,\alpha^2,\alpha^4,\ldots$ takes at most four values, since $f$ has at most four roots by the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem. Two terms agree, say $\alpha^{2^j}=\alpha^{2^i}$ with $j>i$. Also $\alpha\ne0$, since a zero root would make $x$ divide the irreducible quartic. Division now gives $\alpha^{2^j-2^i}=1$. Thus $|\alpha|=1$ and $\alpha^{-1}=\bar\alpha$. Since conjugation fixes the coefficients of $f$, we get $f(\alpha^{-1})=\overline{f(\alpha)}=0$.

### Determine the shape of the quartic

Put $d=f(0)\ne0$. The polynomial $x^4 f(1/x)$ vanishes at $\alpha$ by the preceding paragraph. It has degree four and leading coefficient $d$, so divisibility by the monic @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:df:minimal-polynomial forces $x^4f(1/x)=d f(x)$. Its @[constant coefficient]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is $1$, giving $1=d^2$. If $d=-1$, @[substitution]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism of $x=1$ gives $f(1)=-f(1)$ and hence $f(1)=0$, impossible. Thus $d=1$, and comparing the coefficients of $x^3$ and $x$ gives

$$
f(x)=x^4+ax^3+bx^2+ax+1\qquad(a,b\in\Z).
$$

If $a=0$, the equation $f(\alpha)=0$ says that $\alpha^2$ satisfies $y^2+by+1=0$. But $\alpha^2$ is itself a root of the irreducible quartic $f$, so its minimal degree is four. This proves $a\ne0$ and hence $f(x)\ne f(-x)$. Both polynomials are monic irreducibles: a factorization after substituting $-x$ would give one before substitution as well. Since $f(x)\mid f(x^2)$, replacing $x$ by $-x$ also gives $f(-x)\mid f(x^2)$. By @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean the product of these two distinct @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element divides $f(x^2)$. Both sides are monic of degree eight, so

$$
f(x^2)=f(x)f(-x)=(x^4+bx^2+1)^2-a^2(x^3+x)^2.
$$

### Solve the coefficient equations and check the candidate

On the left $f(x^2)=x^8+ax^6+bx^4+ax^2+1$. On the right, expand the two squares separately:

$$
\begin{aligned}
(x^4+bx^2+1)^2
 &=x^8+2bx^6+(b^2+2)x^4+2bx^2+1,\\
a^2(x^3+x)^2&=a^2x^6+2a^2x^4+a^2x^2.
\end{aligned}
$$

Subtracting shows that the $x^6$ coefficients agree precisely when $a=2b-a^2$, and the $x^4$ coefficients agree precisely when $b=b^2+2-2a^2$. Substitute $b=(a^2+a)/2$ in the second relation and multiply by four. Before collecting powers of $a$, the equation is
$$
2(a^2+a)=(a^2+a)^2+8-8a^2.
$$
Moving the left side to the right and factoring gives

$$
\begin{aligned}
0&=a^4+2a^3-9a^2-2a+8\\
 &=a^2(a^2+2a-8)-(a^2+2a-8)\\
 &=(a^2-1)(a^2+2a-8)\\
 &=(a-1)(a+1)(a-2)(a+4).
\end{aligned}
$$

For $a=-1$, we get $b=0$ and $f(1)=0$. For $a=2$, $b=3$ gives $(x^2+x+1)^2$. For $a=-4$, $b=6$ gives $(x-1)^4$. All three violate irreducibility. The remaining choice $a=b=1$ gives

$$
\boxed{f(x)=x^4+x^3+x^2+x+1.}
$$

For existence, $(x-1)f(x)=x^5-1$, so both $e^{2\pi i/5}$ and its square are roots. Finally, $f(x+1)=x^4+5x^3+10x^2+10x+5$ is @[Eisenstein]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at $5$, as every lower coefficient is divisible by $5$ and the constant is not divisible by $25$. Undoing the @[translation]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation proves $f$ irreducible.
