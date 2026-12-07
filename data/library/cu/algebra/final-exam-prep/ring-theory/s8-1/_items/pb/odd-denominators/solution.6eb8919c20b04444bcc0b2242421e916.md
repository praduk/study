### (a) Factor out all the twos

A nonzero reduced fraction $a/b$ with $b$ odd has its reciprocal in $R$ exactly when $a$ is odd. Thus the @[units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit are precisely the odd-over-odd fractions. Write the numerator of each nonzero fraction as $2^k c$ with $c$ odd. This gives $a/b=2^k u$ with $u=c/b$ a unit. When fractions with odd denominators are multiplied and reduced, cancellation can remove only odd factors. Consequently the exponent $v(2^k u)=k$ is well-defined and adds under multiplication.

For $k=0$ the element is a unit. For $k\ge2$, the factorization $2(2^{k-1}u)$ has two nonunit factors. For $k=1$, any factorization into nonzero elements would split $1$ as a sum of two nonnegative exponents. One exponent must be zero, so that factor is a unit. This proves that the @[irreducible elements]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element are exactly the elements $2u$.

The same elements are @[prime]cu:algebra:final-exam-prep:ring-theory:s8-1:df:prime-element. @[Divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility by $2u$ is equivalent to divisibility by $2$, since $u$ is a unit. For a nonzero product, its exponent is positive precisely when at least one factor has positive exponent. Thus if $2u$ divides a product, it divides one factor. For a zero product one factor is zero, which $2u$ divides. Finally, no element of exponent $k\ge2$ is prime: it divides the product $2(2^{k-1}u)$ but neither factor, since the factors have smaller exponents. This verifies the entire classification.

### (b) Divide by comparing exponents

Set $v(0)=0$. Given $a\in R$ and $b\ne0$, a zero dividend allows quotient and remainder both zero. Otherwise write $a=2^i u$ and $b=2^j w$. If $i\ge j$, then $a/b=2^{i-j}uw^{-1}\in R$, so use this exact quotient and remainder zero. If $i<j$, write $a=0\cdot b+a$. The remainder now satisfies $v(a)=i<j=v(b)$. These cases give exactly the division required for a @[Euclidean domain]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data. The @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings condition holds because $R\subseteq\Q$.
