**Strategy.** Translate primary and radical conditions into powers and products, then use factorization in a PID to classify its primary ideals.

**(a)** For a prime ideal take $m=1$ in @[Primary ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:primary-ideal.

**(b)** Certainly $I\subseteq I'$, and $1\notin I'$ since $I$ is proper. If $x^r,y^s\in I$, each term in the binomial expansion of $(x-y)^{r+s-1}$ contains $x^r$ or $y^s$, so $x-y\in I'$. Since $(cx)^r=c^r x^r\in I$, absorption holds as well. Thus $I'$ is an ideal by @[the ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal.

If $xy\in I'$ and $x\notin I'$, then $x^ny^n\in I$ for some $n$ while $x^n\notin I$. Primaryness gives $(y^n)^m\in I$ and hence $y\in I'$. This proves primality by @[the prime ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal.

**(c)** In a PID, $(0)$ is prime and is its own first power. Otherwise write $I=(d)$ with $d$ a nonzero nonunit by @cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh and @[An ideal containing a unit is the whole ring]cu:algebra:final-exam-prep:ring-theory:s7-4:th:unit-ideal-test. Factor $d=p^e b$ with $p$ irreducible, $e\ge1$, and $p\nmid b$, using @cu:algebra:final-exam-prep:ring-theory:s8-3:th:pid-ufd.

If $b$ were a nonunit then $p^e\notin(d)$ but $p^e b\in(d)$, so $b^m\in(d)$ for some $m$. This would force $p\mid b$ by @[irreducibles are prime in a PID]cu:algebra:final-exam-prep:ring-theory:s8-3:th:pid-irreducible-prime. Thus $b$ is a unit, and $I=(p^e)=(p)^e$ is a power of a prime ideal by @[ideal sums and products]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

**Definitions and results used** · @[Radical of an ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:radical-terms
