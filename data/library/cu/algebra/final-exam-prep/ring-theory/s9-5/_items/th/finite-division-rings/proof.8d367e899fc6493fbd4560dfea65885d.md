**1. Count over the center.** Let $F$ be the @[center]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-terminology of $D$. It is a commutative subring. If $z\in F$ is nonzero, multiplying $zx=xz$ by $z^{-1}$ on both sides gives $xz^{-1}=z^{-1}x$, so $z^{-1}\in F$. Thus $F$ is a field. Write $q=|F|$ and $|D|=q^n$ by @[division-subring counting]cu:algebra:final-exam-prep:ring-theory:s9-5:th:division-subring-count. It suffices to show $n=1$.

**2. Measure a noncentral conjugacy class.** For $a\in D^\times\setminus F$, its @[ring centralizer]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer $C$ is a proper division subring containing $F$. Indeed sums, differences, products and inverses of nonzero elements commuting with $a$ again commute with $a$. Counting $C$ over $F$ and $D$ over $C$ gives $|C|=q^d$ with $d\mid n$ and $d<n$.

The group centralizer of $a$ in $D^\times$ is $C^\times$. Thus its @[conjugacy class size]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size is $(q^n-1)/(q^d-1)$. The @[class equation]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-eqn expresses $q^n-1$ as $q-1$ plus a sum of such class sizes, since the group center is $F^\times$.

**3. Find a common divisor.** Suppose $n>1$. The @[cyclotomic factorization]cu:algebra:final-exam-prep:ring-theory:s9-4:th:cyclotomic-factorization shows that the integer $\Phi_n(q)$ divides $q^n-1$. For each proper divisor $d\mid n$, cancel the factors of $X^d-1$ from $X^n-1$. The factor $\Phi_n(X)$ survives, so $\Phi_n(q)$ also divides every noncentral class size. The class equation now gives $\Phi_n(q)\mid q-1$.

**4. Compare sizes.** For a primitive $n$th root $\zeta$ with $n>1$, we have $\operatorname{Re}(\zeta)<1$, hence

$$
|q-\zeta|^2=q^2-2q\operatorname{Re}(\zeta)+1>(q-1)^2.
$$

There is at least one primitive root and $q-1\ge1$. Multiplying over those roots gives $|\Phi_n(q)|>q-1$, contradicting divisibility of the positive integer $q-1$. Therefore $n=1$ and $D=F$.
