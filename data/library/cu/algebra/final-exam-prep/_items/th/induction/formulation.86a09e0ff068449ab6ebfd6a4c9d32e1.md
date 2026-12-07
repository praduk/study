Let $P(n)$ be a @[statement]cu:algebra:final-exam-prep:df:proof-language for each @[natural number]cu:algebra:final-exam-prep:df:number-systems $n$. **Strong induction** proves $P(n)$ for every $n$ from two hypotheses.

1. **Base case.** Prove $P(0)$.
2. **Inductive step.** For each $n\ge0$, assume $P(k)$ for every $0\le k\le n$ (the **induction hypothesis**) and prove $P(n+1)$.

In **ordinary induction**, the step uses just $P(n)$ to prove $P(n+1)$. This suffices because the strong induction hypothesis includes $P(n)$.

If some $P(m)$ is false, the @[well-ordering principle]cu:algebra:final-exam-prep:df:set-notation gives a least such $m$. Either $m=0$ and the base case fails, or $m>0$ and the step fails at $n=m-1$. In the second case all the earlier statements are true while $P(m)$ is false. This is the @[contrapositive]cu:algebra:final-exam-prep:df:proof-language of the principle.
