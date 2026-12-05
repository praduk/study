**Strategy.** Check the zero-map convention first, then examine the quotient by a nonzero prime kernel.

**Check the map convention.** The printed assertion depends on the convention for homomorphisms. Under the book's @[ring homomorphism convention]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals the zero map $\Z\to\Z$ is a counterexample: $\Z$ is a PID, and a subfield would have the same identity (the only nonzero idempotent of a domain is $1$) and contain an inverse of $2$.

**Use the prime kernel.** For a **nonzero** homomorphism, in particular for a unital one, the assertion holds. Its kernel is proper and prime since its image lies in a domain (@[the ring isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso, @[the prime quotient criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests). If the kernel were nonzero, it would be maximal in the PID by @cu:algebra:final-exam-prep:ring-theory:s8-2:th:pid-maximal, so $\varphi(R)\cong R/\ker\varphi$ would be a subfield of $S$, a contradiction.

Hence the kernel is zero. In fact $\varphi(1)$ is a nonzero idempotent, hence equals $1_S$.

**Definitions and results used** · @[Maximal ideals and field quotients]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field
