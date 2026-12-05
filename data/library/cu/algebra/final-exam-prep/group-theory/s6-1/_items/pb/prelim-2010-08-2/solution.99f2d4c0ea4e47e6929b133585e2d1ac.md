**Strategy.** Pass the homomorphism to a quotient of its image. Show that quotient is both perfect and solvable and compare its derived series.

1. **Form the image quotient.** Set $K=\theta(G)$ and $L=\theta(N)$. Then $L$ is normal in $K$: conjugation by $\theta(g)$ carries $\theta(n)$ to $\theta(gng^{-1})$.

2. **Show the quotient is perfect.** The map $gN\mapsto\theta(g)L$ is a well-defined surjection $G/N\to K/L$ by @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso or directly by coset equality. It carries a commutator to the commutator of its images, so its image of the commutator subgroup is the full commutator subgroup of $K/L$. Thus $K/L$ is perfect, meaning that it equals its commutator subgroup (@[Perfect group]cu:algebra:final-exam-prep:group-theory:s5-4:df:perfect-group).

3. **Apply solvability.** But $K$ is a subgroup of the solvable group $H$, so $K$ and its quotient $K/L$ are solvable by @[subgroup and quotient closure]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-subgroup-image. The derived series of a perfect group stays equal to the group at every step, whereas solvability requires it to reach $1$. Hence $K/L=1$, giving $K=L$.
