**1. Turn rationality into a common-root condition.** Suppose $s=\sqrt[q]{p}+\sqrt[p]{q}$ is rational. Set $\alpha=\sqrt[q]{p}$. Then $\alpha$ is a root of both $F(x)=x^q-p$ and $H(x)=(s-x)^p-q$ in $\mathbb Q[x]$.

**2. Establish irreducibility independently.** @[Eisenstein’s criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein applies to $F$ at $p$ and to $t^p-q$ at $q$. Substituting $t=s-x$ is an automorphism of $\mathbb Q[x]$ because applying it twice returns $x$. It preserves positive degrees and products, so it also preserves irreducibility. Thus $H$ is irreducible.

**3. Compare degrees.** By the @[minimal polynomial test]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test, the minimal polynomial of $\alpha$ divides both irreducibles, so both are its nonzero scalar multiples. This would make their degrees equal. Their degrees are $q$ and $p$, which are distinct. The assumed rational sum is impossible.
