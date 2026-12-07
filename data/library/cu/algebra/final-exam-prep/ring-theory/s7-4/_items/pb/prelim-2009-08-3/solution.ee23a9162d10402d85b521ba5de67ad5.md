### Use the zero ideal to justify cancellation

We want to construct an inverse for an arbitrary $a\ne0$. We will eventually cancel $a$, so first show that cancellation is valid in $R$. The @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal $(0)$ is @[principal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal and proper because $1\ne0$. The hypothesis makes it @[prime]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal. Thus $xy=0$ implies $x=0$ or $y=0$, which says exactly that this @[commutative]cu:algebra:final-exam-prep:ring-theory:s7-1:df:commutative-ring @[unital ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:multiplicative-identity is an @[integral domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings.

### Apply primality to the square of a nonunit

Suppose $0\ne a$ has no inverse. Then $(a^2)$ is proper. Indeed, if it contained $1$, we could write $1=a^2b=a(ab)$, giving $a$ the inverse $ab$. The hypothesis therefore makes $(a^2)$ prime.

Using the square ideal is what turns primality into a useful divisibility statement. We already know $a$ belongs to $(a)$; the stronger membership $a\in(a^2)$ would supply a whole extra factor of $a$ to cancel.

Now $a\cdot a\in(a^2)$. Primality requires at least one factor to belong to $(a^2)$, and both factors are $a$. Membership means precisely that $a=a^2c$ for some $c\in R$. Rewrite this as $a(1-ac)=0$. Since $a\ne0$ and we proved that $R$ has no @[zero divisors]cu:algebra:final-exam-prep:ring-theory:s7-1:df:zero-divisor, $1-ac=0$, so $c$ is an inverse of $a$. This contradicts the choice of $a$. Every nonzero element is invertible, and $R$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field.
