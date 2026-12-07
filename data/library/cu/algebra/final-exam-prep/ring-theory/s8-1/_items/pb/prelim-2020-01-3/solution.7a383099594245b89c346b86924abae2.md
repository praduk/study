### (i) Find the units before testing irreducibility

For a nonzero reduced fraction $a/b\in R$, the reciprocal $b/a$ lies in $R$ precisely when $a$ is odd. Thus every nonzero element can be written $2^k u$ by factoring all powers of two out of its numerator. The remaining fraction $u$ has odd numerator and odd denominator, so it is a unit. Write $v(2^k u)=k$. This exponent adds under multiplication because reducing a product with odd denominator can cancel only odd factors. This is the @[divisibility test by exponents]cu:algebra:final-exam-prep:ring-theory:s8-1:rk:valuation-divisibility in this ring.

By definition an @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element is a nonzero nonunit that cannot be written as a product of two nonunits. Elements of exponent zero are units. Those of exponent $k\ge2$ split as $2\cdot 2^{k-1}u$, with both exponents positive and hence both factors nonunits. An element of exponent one cannot split this way: two positive exponents would add to at least two. Thus the irreducibles are exactly the elements $2u$ with $u$ a unit.

### (ii) Give an explicit quotient and remainder

Use $N(0)=0$ and $N(a)=v(a)$ for $a\ne0$. Let $b$ be a nonzero divisor in the division problem. If the dividend is zero, take both quotient and remainder zero. Otherwise write $a=2^i u$ and $b=2^j w$. If $i\ge j$, the fraction $2^{i-j}uw^{-1}$ belongs to $R$ and multiplication by $b$ gives $a$, so the remainder is zero. If $i<j$, use $a=0\cdot b+a$, whose remainder $a$ satisfies $N(a)=i<j=N(b)$. In each case we have the equality and the remainder bound in the @[Euclidean domain definition]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.
