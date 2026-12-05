**Strategy.** Intersect nested prime ideals, then use reverse inclusion to turn a minimal-prime problem into a maximal-element problem.

Use the standard unital convention in (b), and take the chain in (a) to be nonempty. The empty intersection of ideals is $R$, which is not prime. Without an identity, (b) can fail: the additive group $\Z/2$ with zero multiplication has only the proper ideal $(0)$, which is not prime.

**(a)** The intersection $J$ is an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal by closure in every member, and is proper since it lies in any member. Suppose $a,b\notin J$. Choose $P,Q\in\mathcal C$ with $a\notin P$ and $b\notin Q$. The smaller of $P,Q$ is contained in both and so contains neither $a$ nor $b$. Its @[primality]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal gives $ab$ outside it, hence outside $J$.

**(b)** The set of primes above $I$ is nonempty: there is a @[maximal ideal containing the given ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-exists, which is prime by the @[maximality implies primality]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-implies-prime. Order these primes by reverse inclusion. Each nonempty chain has as an upper bound its intersection by (a). That intersection still contains $I$.

For the empty chain use any prime in the set. @[Zorn's lemma]cu:algebra:final-exam-prep:th:zorn now yields a maximal element in this order, exactly a minimal prime above $I$.

**Definitions and results used** · @[Prime minimal over an ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:minimal-prime
