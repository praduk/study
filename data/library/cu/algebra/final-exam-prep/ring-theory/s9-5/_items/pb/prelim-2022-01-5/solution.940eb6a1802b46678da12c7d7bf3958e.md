### If $a\ne0$, all roots are distinct

The @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions @[splits]cu:algebra:final-exam-prep:ring-theory:s9-1:df:root-factorization in the @[algebraic closure]cu:algebra:final-exam-prep:ring-theory:s9-5:df:algebraic-closure, so there are $2p$ @[roots]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree **counting multiplicity**, its degree. To count distinct roots, differentiate. In characteristic $p$ the term $2p x^{2p-1}$ vanishes, so $f'=a$. If $a\ne0$, this nonzero constant cannot vanish at any root. By the @[repeated-root criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative, each root is simple. Hence there are $\boxed{2p}$ distinct roots.

### If $a=0$, reduce to a quadratic

The @[Frobenius identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers gives $(x^2+b)^p=x^{2p}+b^p$. For $b\in\F_p$ one has $b^p=b$ because the $p$th-power map fixes $1$ and preserves sums. Thus $f=(x^2+b)^p$. Raising a polynomial to the $p$th power multiplies its root @[multiplicities]cu:algebra:final-exam-prep:ring-theory:s9-5:df:multiplicity by $p$ while keeping the same set of roots. It suffices to count the solutions to $x^2=-b$.

- If $b=0$, the only root is $0$, so there is **one** distinct root.
- If $b\ne0$ and $p=2$, take a root $r$ of the quadratic in the closure. Then $x^2+b=(x-r)^2$ since $2r=0$ and $r^2=-b=b$. Thus there is **one** distinct root in this case as well.
- If $p$ is odd and $b\ne0$, choose $r$ with $r^2=-b$ in the closure. Then $r\ne0$ and $2r\ne0$, so $r$ and $-r$ are distinct. The factorization $x^2+b=(x-r)(x+r)$ exhausts the quadratic. There are **two** distinct roots.
