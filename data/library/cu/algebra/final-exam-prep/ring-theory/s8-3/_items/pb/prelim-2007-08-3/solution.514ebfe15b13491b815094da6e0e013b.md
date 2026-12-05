**Strategy.** Cancel the gcd to compute the colon ideal; in reverse, use a colon ideal generator to prove each irreducible is prime.

**Compute the colon ideal.** In a UFD use the gcd $d$ in @cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-gcd and write $a=da'$, $b=db'$ with $a',b'$ relatively prime. Then $b\mid ax$ exactly when $b'\mid a'x$, equivalently $b'\mid x$ by prime factorization. Thus $I_{a,b}=(b')$. See @[the definition of a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition and @[the principal ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal.

**Prove irreducibles are prime.** Conversely take an irreducible $p$ and an element $a$ with $p\nmid a$; in particular $a\ne0$. Since $I_{a,p}=(c)$ contains $p$, $c\mid p$. If $c$ were a unit then $1\in I_{a,p}$ and $p\mid a$, a contradiction. Irreducibility implies $c$ is associate to $p$.

Therefore $p\mid ax$ implies $x\in I_{a,p}=(p)$. This proves every irreducible is prime. The assumed factorization supplies existence; for uniqueness take an irreducible on one side of an equality of products, use primality to find an associate on the other side, cancel in the domain, and induct on the number of factors (@[the domain axioms]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings and @[the prime element definition]cu:algebra:final-exam-prep:ring-theory:s8-1:df:prime-element).

**Definitions and results used** · @[Greatest common divisor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:ring-gcd
