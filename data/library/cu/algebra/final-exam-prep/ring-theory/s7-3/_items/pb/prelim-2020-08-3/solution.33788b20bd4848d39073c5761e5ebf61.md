**Strategy.** Use distributivity for the commutative case and two matrix units for the counterexample.

**(a)** Certainly $0\in N$, and if $a^m=b^n=0$ then every term of the binomial expansion of $(a-b)^{m+n-1}$ contains $a^m$ or $b^n$. Commutativity permits this expansion, so the difference is nilpotent. For $r\in R$, $(ra)^m=r^ma^m=0$. This is the ideal criterion in @[the ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal.

**(b)** In $M_2(\Q)$ take $A=E_{12}$ and $B=E_{21}$. Each has square zero, but $(A+B)^2=I$ by the matrix unit multiplication rule in @[Matrix unit]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit. Thus $A+B$ is invertible and no positive power can vanish. Closure under addition fails.

**Definitions and results used** · @[Nilpotent element]cu:algebra:final-exam-prep:ring-theory:s7-1:df:nilpotent · @[Binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial
