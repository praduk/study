**Strategy.** Find an element divisible by arbitrarily high powers of a fixed nonunit and compare that with finite factorization.

**Find unbounded divisibility.** Let $R=\Z+x\Q[x]$. The constant $2$ is a nonunit since $1/2\notin R$. But $2^n$ divides $x$ in $R$ for **every** $n\ge1$, since $x/2^n$ still has integer constant term zero.

**Contradict unique factorization.** If $R$ were a UFD, the nonunit $2$ would have an irreducible divisor $\pi$. Then $\pi^n\mid x$ for every $n$, contradicting the finite exponent of $\pi$ in a factorization of $x$.

Here $R$ is a domain because it is a subring of $\Q[x]$ (@[the domain axioms]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings and @cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree); existence and uniqueness of finite irreducible factorizations is exactly @[the definition of a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition.

**Definitions and results used** · @[Unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit
