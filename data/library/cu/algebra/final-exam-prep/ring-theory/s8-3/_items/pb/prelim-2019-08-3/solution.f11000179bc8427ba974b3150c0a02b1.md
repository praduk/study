**Strategy.** Compare two irreducible factorizations of a product divisible by the generator.

**Check properness.** Let $r$ be irreducible in the UFD $R$. Its ideal $(r)$ is proper since $r$ is a nonunit (@[the definition of a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, @[the principal ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal).

**Verify primality.** If $ab\in(r)$ and $a,b\ne0$, then $ab=rc$ with $c\ne0$. Factor nonunits on both sides into irreducibles (treat units as empty products). By uniqueness up to associates and reordering, a factor associated to $r$ appears in the factorization of $a$ or of $b$.

Thus $a\in(r)$ or $b\in(r)$. If either is zero the same implication holds immediately. This is the prime ideal criterion and proves the UFD implication of @[irreducibles are prime in a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-irreducible-prime.

**Definitions and results used** · @[Prime element]cu:algebra:final-exam-prep:ring-theory:s8-1:df:prime-element · @[Prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal
