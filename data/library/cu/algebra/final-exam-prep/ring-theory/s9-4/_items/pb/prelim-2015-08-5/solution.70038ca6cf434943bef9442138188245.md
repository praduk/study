**1. Show that squaring preserves the root set.** The monic $f$ is irreducible over $\mathbb Q$ by the @[primitive polynomial criterion]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility. Since $f(\alpha^2)=0$, the @[minimal polynomial test]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test gives $f(x)\mid f(x^2)$. Consequently $f(z)=0$ implies $f(z^2)=0$ for every complex root $z$.

**2. Obtain a reciprocal quartic.** The iterated squares of $\alpha$ lie in the root set of $f$, which has at most four elements by successive applications of the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem. Thus $\alpha^{2^i}=\alpha^{2^j}$ for some $i<j$. Since $f$ is an irreducible quartic, $f(0)\ne0$ (otherwise $x$ divides $f$), so $\alpha\ne0$. Hence it is a @[root of unity]cu:algebra:final-exam-prep:group-theory:s1-1:df:roots-of-unity. In particular $1/\alpha=\bar\alpha$ is also a root, since $f$ has real coefficients.

Let $d=f(0)\ne0$. The reverse polynomial $x^4f(1/x)$ vanishes at $\alpha$. It is a scalar multiple of the minimal polynomial $f$, and its leading coefficient gives that scalar as $d$. Comparing constant terms in $x^4f(1/x)=d f(x)$ gives $1=d^2$. If $d=-1$, evaluating at one would give $f(1)=0$, impossible for an irreducible quartic. Thus $d=1$. Therefore

$$
f(x)=x^4+ax^3+bx^2+ax+1,\qquad a,b\in\mathbb Z.
$$

**3. Determine a polynomial identity.** If $a=0$, then $\alpha^2$ is a root of $y^2+by+1$, contradicting its minimal polynomial $f$ of degree four. Hence $f(x)$ and $f(-x)$ are distinct monic irreducibles (substitution $x\mapsto -x$ is its own inverse). We already know $f(x)\mid f(x^2)$. Substituting $-x$ gives $f(-x)\mid f((-x)^2)=f(x^2)$ as well. By @[polynomial factorization]cu:algebra:final-exam-prep:ring-theory:s9-3:th:polynomial-ufd and equality of the leading coefficients and degrees,

$$
f(x^2)=f(x)f(-x)=(x^4+bx^2+1)^2-a^2(x^3+x)^2.
$$

**4. Solve for the coefficients.** Comparing $x^6$ and $x^4$ yields $2b=a^2+a$ and $b=b^2+2-2a^2$. Substituting the first in the second gives $(a-1)(a+1)(a-2)(a+4)=0$. For $a=-1$, $b=0$ and $f(1)=0$. For $a=2$ the polynomial is $(x^2+x+1)^2$, and for $a=-4$ it is $(x-1)^4$. All three contradict irreducibility. The remaining value $a=1$ gives $b=1$.

**5. Verify existence.** The result is $f=x^4+x^3+x^2+x+1$. Its translate $f(x+1)=x^4+5x^3+10x^2+10x+5$ is irreducible by @[Eisenstein’s criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at five. The @[translation of the variable]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation transfers irreducibility back to $f$. A primitive fifth root and its square are both nonidentity fifth roots, hence zeros of $(x^5-1)/(x-1)=f(x)$.
