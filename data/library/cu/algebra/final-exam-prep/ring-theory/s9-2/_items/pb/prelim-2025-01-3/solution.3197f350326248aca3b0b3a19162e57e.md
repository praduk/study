### (a) Contract the prime ideal to the subring

The @[contraction]cu:algebra:final-exam-prep:ring-theory:s7-4:df:ideal-extension-contraction of $P$ to $S$ is $Q=S\cap P$. It contains zero, is closed under subtraction, and absorbs multiplication by elements of $S$ because $P$ has those properties in $R$. If $a,b\in S$ and $ab\in Q$, then $ab\in P$. Since $P$ is @[prime]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, one of $a,b$ lies in $P$. That element already belongs to $S$, so it belongs to $Q$.

There is one more requirement for primality: $Q$ must be proper. Under the convention $1_R\in S$, the element $1_R$ belongs to $S$ but lies outside $P$, so $Q\ne S$. More generally the same proof works whenever $S\nsubseteq P$. If a @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring may omit $1_R$, the assertion as stated needs this qualification. For example, in $\Z$ take $S=P=2\Z$. Then $P$ is prime in $\Z$ but $S\cap P=S$.

### (b) Identify the quotient by $(2,x)$

Send $h(x)\in\Z[x]$ to $h(0)\bmod 2$ in $\F_2$. This @[ring map]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals is onto because it hits both $0$ and $1$. Its kernel consists of the polynomials with even @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions. Such a polynomial has the form $2m+xk(x)$, and conversely every polynomial of that form maps to zero. Thus the kernel is $(2,x)$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso gives $\Z[x]/(2,x)\cong\F_2$. A @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings, so the @[quotient criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests proves $(2,x)$ is prime.

### (c) Lift a generator after reducing modulo a prime integer

By (a), $P\cap\Z$ is a nonzero proper prime ideal of $\Z$. It has a positive generator $p>1$. If $p=ab$ with $1<a,b<p$, primality would put $a$ or $b$ in $(p)$, impossible. Thus $p$ is prime. Since $p\in P$, all polynomials with coefficients divisible by $p$ lie in $P$.

Now @[reduce coefficients]cu:algebra:final-exam-prep:ring-theory:s9-1:th:coefficient-reduction modulo $p$. Write $\bar h$ for the reduction of a polynomial $h$. Its kernel is $(p)$, since reduction gives the zero polynomial exactly when every coefficient is an integer multiple of $p$. The reduction map onto $\F_p[x]$ sends $P$ to an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal. Every ideal of this @[polynomial ring over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean is principal, so choose a generator $\bar g$ of the image and choose $g\in P$ reducing to it. If the image is zero, take $g=0$.

Given $h\in P$, we have $\bar h=\bar q\,\bar g$ for some $\bar q\in\F_p[x]$. Lift its coefficients to obtain $q\in\Z[x]$. Then $h-qg$ reduces to zero, meaning $h-qg=pk$ for an integer polynomial $k$. This puts $h$ in $(p,g)$. Conversely both $p$ and $g$ belong to $P$, so $(p,g)\subseteq P$. Hence $P=(p,g)$ as required.
