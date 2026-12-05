**Strategy.** Check irreducibility of the cubic, reduce powers, and solve the resulting coefficient equations.

Use @cu:algebra:final-exam-prep:ring-theory:s9-5:df:early-quotient-roots. For each residue $a$ modulo $3$, $a^3=a$, so $p$ has no root there. The @[degree-two-or-three root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small makes $p$ irreducible. Thus evaluation at $\alpha$ identifies $\F_3[\alpha]$ with $\F_3[x]/(p)$ by @[the polynomial quotient theorem]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient and @[the ring isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso. By @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division each element has a unique representative of degree below three. This will certify minimum degrees throughout.

**(i)** The relation $\alpha^3-\alpha=1$ gives $\alpha^{-1}=\alpha^2-1$.

**(ii)** For $c=0,1,-1$, $(\alpha+c)^3-(\alpha+c)-1=0$ in characteristic three. These three distinct elements exhaust the cubic's roots by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

**(iii)** Set $\beta=\alpha^2$. Squaring $\alpha(\beta-1)=1$ gives $\beta(\beta-1)^2=1$, so $q(T)=T^3+T^2+T-1$ annihilates $\beta$. Its values at $0,1,-1$ are respectively $-1,2,-2$ modulo $3$, all nonzero. Thus $q$ is irreducible by the cubic test and is the monic polynomial of least positive degree annihilating $\beta$ (divide any annihilator by $q$ or use the kernel of evaluation).

**(iv)** Squaring the other two roots from (ii) gives $\alpha^2-\alpha+1$ and $\alpha^2+\alpha+1$. Each satisfies $q$ by the same squared identity. Neither coincides with $\alpha^2$ or the other, by uniqueness of reduced representatives. All requested expressions have degree at most two, so none can be shortened to lower degree.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Normal forms modulo a monic polynomial]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form
