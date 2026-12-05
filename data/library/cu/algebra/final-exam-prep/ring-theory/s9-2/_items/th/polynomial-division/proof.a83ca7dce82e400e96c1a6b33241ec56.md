**Cancel the leading term.** Let $u$ be the leading coefficient of $b$, a unit. For a nonzero dividend of degree $m\ge n=\deg b$ and leading coefficient $v$, subtract $vu^{-1}x^{m-n}b$. This cancels its @[leading term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree. Continue until the remainder is zero or has degree below $n$. The sum of the recorded multipliers $vu^{-1}x^{m-n}$ is the quotient. For the zero dividend take $q=r=0$.

**Prove uniqueness.** For uniqueness, $(q-q')b=r'-r$. If $q-q'\ne0$ has leading coefficient $w$, then $wu\ne0$ since $u$ is a unit. The left side therefore has degree $\deg(q-q')+n\ge n$, even if the coefficient ring has zero divisors. The right side is zero or has smaller degree.

Hence $q=q'$ and $r=r'$. Over a larger field the same quotient and remainder satisfy the same defining conditions, so neither changes.
