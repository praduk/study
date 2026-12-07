### (a) Use the given cosine to generate all five roots

Write $\zeta=e^{2\pi i/11}$. The given root is $\zeta+\zeta^{-1}$, suggesting that we try $z+z^{-1}$ for other powers $z$ of $\zeta$. Put $t=z+z^{-1}$ and $u_j=z^j+z^{-j}$ for $z\ne0$. Multiplying out $t u_j$ gives $u_{j+1}+u_{j-1}$. Starting from $u_0=2$ and $u_1=t$, repeated subtraction gives

$$
\begin{aligned}
u_2&=t^2-2,& u_3&=t^3-3t,\\
u_4&=t^4-4t^2+2,&u_5&=t^5-5t^3+5t.
\end{aligned}
$$

Adding $1+u_1+\cdots+u_5$ gives exactly $f(t)$. On the other hand, that sum is $z^{-5}+z^{-4}+\cdots+z^5$. Thus

$$
z^5f(z+z^{-1})=1+z+\cdots+z^{10}.
$$

For $z=\zeta^k$, $1\le k\le5$, multiplication of the right side by $z-1$ gives $z^{11}-1=0$, and $z\ne1$. Hence the five numbers

$$
\boxed{2\cos(2\pi k/11),\qquad k=1,2,3,4,5}
$$

are roots. Their angles increase strictly between $0$ and $\pi$, where cosine decreases strictly, so they are distinct. The @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem then gives five distinct @[linear factors]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree of the degree-five polynomial, exhausting its roots. Each number also equals $u_k$ computed from the given root $t=\zeta+\zeta^{-1}$, so these expressions all lie in $K$.

### (b) Shift the variable and apply Eisenstein

The identity above evaluated at $z=1$ gives $f(2)=11$, suggesting a shift by two. Using the @[binomial theorem]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial to expand each power and collect terms gives

$$
f(x+2)=x^5+11x^4+44x^3+77x^2+55x+11.
$$

For example, the coefficient of $x^4$ is $5\cdot2+1=11$, from the first two powers in $f$. The shifted polynomial is monic, all its lower coefficients are divisible by $11$, and its @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is not divisible by $121$. Hence it is @[Eisenstein]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at $11$ and @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element over $\Q$. Any factorization of $f(x)$ over $\Q$ would give two positive-degree factors of $f(x+2)$ by @[translation]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation. Thus $f$ itself is irreducible.
