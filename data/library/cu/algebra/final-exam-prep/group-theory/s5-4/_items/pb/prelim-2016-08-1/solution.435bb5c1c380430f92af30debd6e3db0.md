**Strategy.** Use Sylow counting to obtain the two larger normal factors. Compare automorphism group orders to show that the remaining prime-order factor centralizes both.

1. **Find the two normal Sylow subgroups.** By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow the number of Sylow $13$-subgroups is one of $1,7,11,77$ and is $1$ modulo $13$, hence is $1$. The corresponding options for $11$ are $1,7,13,91$, and only $1$ is $1$ modulo $11$.

2. **Combine the normal factors.** The normal subgroups $P_{11},P_{13}$ intersect trivially, so they commute and form a normal cyclic subgroup $A$ of order $143$ by @cu:algebra:final-exam-prep:group-theory:s5-4:th:internal-product and @cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic.

3. **Test the remaining conjugation action.** Choose $P_7$ of order $7$. Its conjugation action on each of $P_{11}$ and $P_{13}$ is trivial: its image has order dividing $7$ and respectively $10,12$ by @cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut and @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

4. **Find a generator.** Consequently $P_7$ commutes with $A$, intersects it trivially and, by @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size, generates all of $G$ with $A$. A generator of each of these commuting cyclic factors gives a product of order $7\cdot143$ by @cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic, so $G\cong C_{1001}$.
