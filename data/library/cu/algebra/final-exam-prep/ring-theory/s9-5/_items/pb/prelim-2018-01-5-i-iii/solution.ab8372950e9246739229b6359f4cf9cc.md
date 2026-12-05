**Strategy.** Use the derivative for multiplicity, translation in prime characteristic for the other roots, and compare numerator and denominator degrees for a rational-function root.

**(i)** Separable here means that no root is repeated. Since the formal derivative is $g'=-1$, it shares no factor with $g$; apply @cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative.

**(ii)** The intermediate binomial coefficients of a $p$th power vanish in characteristic $p$ since $p\mid\binom pi$ for $0<i<p$. Thus $g(\alpha+1)=g(\alpha)+1-1=0$. Repeating gives the $p$ distinct roots $\alpha+b$; degree $p$ excludes further roots by @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

**(iii)** Write a putative root $a/b$ in lowest terms in $\F_p[t]$, $b\ne0$ (@[Field of fractions]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field, @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division). Clearing denominators gives $a^p-ab^{p-1}+tb^p=0$, so $b\mid a^p$. Unique factorization (@[unique factorization in polynomial rings]cu:algebra:final-exam-prep:ring-theory:s9-3:th:polynomial-ufd) forces $b$ to be a unit. A constant root $u$ cannot satisfy $u^p-u=-t$. For a polynomial $u$ of degree $d>0$, $u^p-u$ has degree $pd>1$ by @cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree, also impossible.

**Definitions and results used** · @[Frobenius power identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers · @[Rational function]cu:algebra:final-exam-prep:ring-theory:s9-1:df:rational-function
