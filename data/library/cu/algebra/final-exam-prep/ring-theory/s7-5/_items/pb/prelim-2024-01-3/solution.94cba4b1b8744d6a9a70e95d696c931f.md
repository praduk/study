### (a) Determine which fractions have inverses

Take $a/b\in A$ with $p\nmid b$. If $p\nmid a$, the reciprocal $b/a$ also has denominator @[prime to]cu:algebra:final-exam-prep:df:integer-gcd $p$ and hence belongs to $A$. Conversely, an inverse $c/d\in A$ would give $ac=bd$. The right side is not divisible by $p$, so $p$ cannot divide $a$. This proves the @[unit criterion]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit here: exactly the fractions whose numerator is prime to $p$ are units.

### (b) Verify the proposed prime ideals

First $(0)$ is prime because $A$ is a @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring of the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field $\Q$, so a product can be zero only if a factor is zero. Next, the @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal $(p)$ consists exactly of the fractions with numerator divisible by $p$. Indeed, $a/b=p((a/p)/b)$ if $p\mid a$, and multiplying any allowed fraction by $p$ gives such a numerator.

This description is independent of the chosen fraction. If $a/b=a'/b'$ with $p\nmid bb'$, then $ab'=a'b$. Reducing this equality modulo $p$, both denominators are invertible. Consequently $a$ is zero modulo $p$ exactly when $a'$ is.

By (a), $(p)$ consists of all nonunits, so $1\notin(p)$. If $(a/b)(c/d)\in(p)$, its numerator $ac$ is divisible by $p$. Primality of the integer $p$ gives $p\mid a$ or $p\mid c$. Thus at least one factor belongs to $(p)$, proving that it is a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal.

### (b) Exclude any other prime ideal

Take a nonzero prime ideal $P$ and a nonzero element $a/b\in P$. A proper ideal contains no unit, since multiplying a unit by its inverse would put $1$ in the ideal. By (a), write $a=p^k a'$ with $k\ge1$ and $p\nmid a'$. Then $a/b=p^k u$ with $u=a'/b$ a unit. Multiplying by $u^{-1}$ gives $p^k\in P$. Repeatedly applying primality to $p\cdot p^{k-1}$ gives $p\in P$. Hence $(p)\subseteq P$. Every member of $P$ is a nonunit and we identified all nonunits with $(p)$, so $P\subseteq(p)$ as well. The complete list is $\boxed{(0),\ (p)}$.
