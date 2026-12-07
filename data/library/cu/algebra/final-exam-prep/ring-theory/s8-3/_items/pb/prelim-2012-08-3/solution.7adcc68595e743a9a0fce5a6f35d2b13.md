### (a) A prime ideal is primary

Suppose $ab\in P$ and $a\notin P$ for a prime ideal $P$. By @[primality]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, $b\in P$. This is precisely the conclusion required by the @[primary ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:primary-ideal, with exponent $m=1$.

### (b) Prove that the radical is an ideal before proving it prime

Write $I'=\sqrt I$. It contains $I$ because exponent one is allowed, and omits $1$ because every power of $1$ is $1\notin I$. For $x,y\in I'$ choose $r,s\ge1$ with $x^r,y^s\in I$. In the @[binomial expansion]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial of $(x-y)^{r+s-1}$, a term with fewer than $r$ copies of $x$ has at least $s$ copies of $y$. Thus each term is a multiple of $x^r$ or $y^s$ and belongs to $I$. The sum is in $I$, proving $x-y\in I'$. Also $(cx)^r=c^rx^r\in I$ for every $c\in R$, so $cx\in I'$. Together with $0\in I$ these are the @[ideal conditions]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal.

Now suppose $xy\in I'$ and $x\notin I'$. For some $n\ge1$ we have $x^ny^n=(xy)^n\in I$, whereas $x^n\notin I$ since no positive power of $x$ belongs to $I$. Apply primaryness of $I$ to $x^n$ and $y^n$. It gives $(y^n)^m\in I$ for some $m\ge1$. Thus $y^{nm}\in I$, so $y\in I'$. This proves $I'$ is prime.

### (c) Rule out a second prime factor of a generator

In a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh the zero ideal is prime because the @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings, so it is the first power of a prime ideal. Any other proper primary ideal has the form $I=(d)$ with $d$ a nonzero @[nonunit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit. Since @[every PID is a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:th:pid-ufd, choose one @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element $p$ of $d$ and remove all its copies, writing $d=p^e b$ with $e\ge1$ and $p\nmid b$.

Suppose $b$ is a nonunit. Then $p^e\notin (d)$: an equality $p^e=dp'=p^ebp'$ would cancel to $1=bp'$. But $p^eb=d\in I$. Primaryness would give $b^m\in I$ for some $m$, so $b^m=dt=p^ebt$ for some $t\in R$. This gives $p\mid b^m$. In a PID an @[irreducible is prime]cu:algebra:final-exam-prep:ring-theory:s8-3:th:pid-irreducible-prime. Applying primality to the $m$ factors of $b^m$ forces $p\mid b$, a contradiction. Thus $b$ is a unit. We conclude $I=(p^e)=(p)^e$. The equality follows because a product of $e$ multiples of $p$ is divisible by $p^e$, and $p^e$ itself belongs to the product ideal. Primality of the element $p$ makes $(p)$ a prime ideal, as required.
