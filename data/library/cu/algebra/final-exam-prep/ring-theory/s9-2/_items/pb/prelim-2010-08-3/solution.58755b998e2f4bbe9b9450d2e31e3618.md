### Why each variable is prime and irreducible

Set $x=0$. This sends $k[x,y,z]$ onto $k[y,z]$, since every @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions in $y,z$ already lies in the source. The kernel consists of the polynomials whose terms all contain $x$, namely $(x)$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso identifies the quotient by $(x)$ with $k[y,z]$, an @[integral domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree. By the @[prime ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests, $(x)$ is prime. Thus if $x$ divides a product, it divides one of the factors. Also $x$ is nonzero and is a @[nonunit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit because $(x)$ is proper. This proves $x$ is a @[prime element]cu:algebra:final-exam-prep:ring-theory:s8-1:df:prime-element, hence @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-3:th:prime-irreducible. For the last implication, if $x=ab$, primality gives $x\mid a$ or $x\mid b$. In the first case $a=xc$ gives $x=xcb$ and cancellation gives $1=cb$, making $b$ a unit. In the second case the same argument makes $a$ a unit. Relabeling the variables gives the same conclusions for $y$ and $z$.

### Embed the quadratic quotient in a polynomial ring

We want to realize the relation $xy=z^2$ inside a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. Define $\phi:k[x,y,z]\to k[s,t]$ by $x\mapsto s^2$, $y\mapsto t^2$, $z\mapsto st$. Then $xy-z^2$ maps to zero. We must check that this relation accounts for the *whole* kernel.

Regard a polynomial $P$ as a polynomial in $z$ with coefficients in $k[x,y]$. The divisor $z^2-xy$ is @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree in $z$, so @[division with monic divisor]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division gives

$$
P=(z^2-xy)Q+A(x,y)+zB(x,y).
$$

Under $\phi$, a @[monomial]cu:algebra:final-exam-prep:ring-theory:s9-1:df:monomial $x^iy^j$ in $A$ becomes $s^{2i}t^{2j}$. A monomial $zx^iy^j$ in $zB$ becomes $s^{2i+1}t^{2j+1}$. The exponent pairs within each list are distinct, and an even-even pair cannot equal an odd-odd pair. Equality of @[polynomials]cu:algebra:final-exam-prep:ring-theory:s9-1:df:multivariate means equality coefficient by coefficient. Therefore $\phi(P)=0$ forces every coefficient of $A$ and $B$ to vanish.

It follows that $\ker\phi=(z^2-xy)=(xy-z^2)$. The first @[isomorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ring-isomorphism theorem identifies the desired quotient with the image of $\phi$ in $k[s,t]$. Products of nonzero elements there stay nonzero, so the quotient is an integral domain.
