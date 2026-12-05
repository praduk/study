**Strategy.** Translate the variable to expose the nontrivial fifth roots of unity and list the powers of one translated root.

**Identify a fifth-root polynomial.** Translate the variable. In characteristic two,

$$
f(1+t)=t^4+t^3+t^2+t+1,\qquad
(t-1)f(1+t)=t^5-1.
$$

**Generate the roots.** Take a root $r\in E$ and set $\gamma=1+r$. Since $f(1+\gamma)=0$, we have $\gamma^5=1$; $\gamma\ne1$ since $f(0)=1$. Its @[multiplicative order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order is therefore $5$. For $j=1,2,3,4$, each $\gamma^j$ is a nonidentity fifth root, so the identity above shows $1+\gamma^j$ is a root of $f$. They are distinct because $\gamma$ has order five, and the @[degree bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound exhausts the roots. Besides $1+\gamma$, the answers are $1+\gamma^2$, $1+\gamma^3$, and $\gamma+\gamma^2+\gamma^3$, the last using $1+\gamma^4=\gamma+\gamma^2+\gamma^3$.

Only arithmetic with the given roots is used.

**Definitions and results used** · @[Translation preserves polynomial irreducibility]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation
