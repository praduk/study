### (a) The intersection of a nonempty chain of primes

Let $J=\bigcap_{P\in\mathcal C}P$, with $\mathcal C$ nonempty. It is an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal because subtraction and multiplication by @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms elements preserve membership in every $P$. It is proper because it is contained in any chosen member of the chain, and that member is proper. Nonemptiness matters: the empty intersection is the whole ring.

To check @[primality]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, suppose $a,b\notin J$. There is some $P$ with $a\notin P$ and some $Q$ with $b\notin Q$. These witnesses might be different. Since the ideals form a chain, one contains the other. The smaller ideal $T$ is contained in **both**, so it contains neither $a$ nor $b$. As $T$ is prime, $ab\notin T$, hence $ab\notin J$. This is exactly the contrapositive of primality for $J$.

### (b) Produce a minimal prime above a proper ideal

Assume $R$ has an identity. Consider all prime ideals containing $I$. At least one exists: a @[maximal ideal containing a proper ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-exists exists and @[every maximal ideal is prime]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-implies-prime in a @[commutative]cu:algebra:final-exam-prep:ring-theory:s7-1:df:commutative-ring @[unital ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:multiplicative-identity.

Here is the existence argument for that first prime. Order the proper ideals containing $I$ by inclusion. The union of a nonempty chain is an ideal: two elements of the union lie together in one member, where subtraction is allowed, and each member absorbs multiplication. The union still omits $1$, and the empty chain has upper bound $I$. Zorn gives a maximal proper ideal $M$ above $I$. To see it is prime, let $ab\in M$ with $a\notin M$. Then $M+(a)=R$, so $1=m+ra$ for some $m\in M$, $r\in R$. Multiplying by $b$ gives $b=mb+rab\in M$.

Order these primes by **reverse inclusion**, so moving up means moving to a smaller ideal. Every nonempty chain has an @[upper bound]cu:algebra:final-exam-prep:df:chain-bound in this order. Its intersection still contains $I$, is prime by (a), and is contained in every member. The empty chain has any prime above $I$ as an upper bound. Thus all the hypotheses of @[Zorn's lemma]cu:algebra:final-exam-prep:th:zorn hold. It gives a @[maximal element]cu:algebra:final-exam-prep:df:maximal-element of the reverse order, hence a prime above $I$ that contains no smaller prime above $I$. This is a @[minimal prime above an ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:minimal-prime.

If the word “ring” allows rings without identity, (b) can fail. Give the additive group $\Z/2\Z$ the multiplication $xy=0$ for all $x,y$. Its only proper ideal is $(0)$, and the product of two nonzero elements belongs to $(0)$, so this ideal is not prime.
