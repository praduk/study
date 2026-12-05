**Strategy.** Compare root multiplicities in the polynomial, its derivative, and their monic gcd.

**Extend the Bézout identity.** Choose the monic gcd. First check that computing it in $K[x]$ does the required job over $\overline K$. The divisibilities $g\mid f,f'$ persist there, and @[Bézout]cu:algebra:final-exam-prep:ring-theory:s8-1:th:euclidean-gcd from @[polynomial division]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division gives $g=uf+vf'$ with $u,v\in K[x]$. Every common divisor over $\overline K$ therefore still divides $g$.

**Compare root multiplicities.** For a root $\alpha$ of @[multiplicity]cu:algebra:final-exam-prep:ring-theory:s9-5:df:multiplicity $m\ge1$ write $f=(x-\alpha)^m h$ with $h(\alpha)\ne0$. The @[formal derivative]cu:algebra:final-exam-prep:ring-theory:s9-4:df:polynomial-derivative satisfies the product rule (check products of monomials, then distribute over sums). Thus

$$
f'=(x-\alpha)^{m-1}\bigl(mh+(x-\alpha)h'\bigr).
$$

The bracket at $\alpha$ is $mh(\alpha)\ne0$ because the characteristic is zero. The exponent of $x-\alpha$ in the gcd is therefore exactly $\min(m,m-1)=m-1$ by @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean. In $F=f/g$ it is exactly one. Conversely $F$ divides $f$, so every zero of $F$ was a zero of $f$.

**Definitions and results used** · @[Computing gcds from prime exponents]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-gcd
