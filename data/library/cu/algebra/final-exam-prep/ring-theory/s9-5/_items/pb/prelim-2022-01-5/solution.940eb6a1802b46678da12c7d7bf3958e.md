**Strategy.** Separate the cases where the formal derivative is zero or nonzero and factor off the characteristic power in the first case.

**Count with the derivative.** The closure contains a full factorization into linear factors. Counting with multiplicity there are always $2p$ roots. For distinct roots, first compute the @[formal derivative]cu:algebra:final-exam-prep:ring-theory:s9-4:df:polynomial-derivative to obtain $f'=a$. If $a\ne0$, no root is repeated, giving $2p$ distinct roots.

**Separate the remaining cases.** If $a=0$, then $f=(x^2+b)^p$. Indeed in characteristic $p$ the intermediate binomial coefficients vanish and $b^p=b$ for $b\in\F_p$ (for $b\ne0$, use @[Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange in $\F_p^\times$). If $p=2$, squaring is injective in a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field, since equal squares have difference $(u-v)^2=0$; there is one distinct root.

If $p$ is odd and $b=0$, again there is one. If $p$ is odd and $b\ne0$, a square root $r$ of $-b$ exists in the closure, and $r,-r$ are distinct. They are the two roots since a quadratic has @[at most two]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

**Definitions and results used** · @[Repeated roots and the derivative]cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative · @[Multiplicity of a polynomial root]cu:algebra:final-exam-prep:ring-theory:s9-5:df:multiplicity
