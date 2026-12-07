### Translate a root to obtain an element of order five

The @[substitution]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism $x=1+t$ turns the equation into one for @[roots of unity]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. In @[characteristic two]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic, $(1+t)^4=1+t^4$ and $(1+t)^3=1+t+t^2+t^3$. Thus

$$
f(1+t)=t^4+t^3+t^2+t+1,\qquad (t-1)f(1+t)=t^5-1.
$$

Since $E$ is a @[splitting field]cu:algebra:final-exam-prep:ring-theory:s9-1:df:root-factorization, take any root $r\in E$ of $f$ and put $\gamma=1+r$. Then $1+\gamma=r$, so the displayed identity implies $\gamma^5=1$. If $\gamma=1$, we would have $r=0$, contrary to $f(0)=1$. Its @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order therefore divides the prime $5$ and is greater than one, so it is exactly five.

### Find all the other roots in the requested form

For each $j=1,2,3,4$, the element $\gamma^j$ has fifth power one and is different from one. The latter follows because $5$ does not divide $j$. Substituting $t=\gamma^j$ in the identity and cancelling $t-1\ne0$ gives $f(1+\gamma^j)=0$. These four values are distinct, since equality of two of them would imply equality of two different powers of $\gamma$ with exponents from $1$ through $4$. By the @[root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound they exhaust the @[quartic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree.

The choice $j=1$ gives $r$, the root named in the question. We therefore keep $j=2,3,4$ when listing the other roots. For $j=2,3$, the expressions $1+\gamma^j$ already have degree at most three. For $j=4$, the equation $f(1+\gamma)=0$ reads $\gamma^4+\gamma^3+\gamma^2+\gamma+1=0$, so $1+\gamma^4=\gamma+\gamma^2+\gamma^3$. The other three roots are therefore

$$
\boxed{1+\gamma^2,\quad 1+\gamma^3,\quad \gamma+\gamma^2+\gamma^3.}
$$
