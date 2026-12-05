**Strategy.** Translate a transitive action into a subgroup index. Exhibit the possible subgroup orders and exclude the remaining candidate with an index-two quotient.

1. **Replace orbit sizes with indices.** For a nonempty transitive action, @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits and @cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action say the possible sizes are the indices of subgroups in $A_4$. Its order is $12$ by @[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map.

2. **Exhibit subgroups.** It contains subgroups of orders $1,2,3,4,12$: use the trivial group, $\langle(12)(34)\rangle$, $\langle(123)\rangle$, the identity together with the three double transpositions, and $A_4$. The order-four set is closed since the product of two distinct double transpositions is the third.

3. **Exclude an index-two subgroup.** The only remaining possible subgroup order by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange is $6$. Such a subgroup would have index two, hence be the kernel of a surjection $A_4\to C_2$ (@[the index-two criterion]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two). All 3-cycles would map to $1$, so the kernel would contain the identity and the eight 3-cycles (choose three letters in four ways and one of two orientations), impossible for a six-element kernel.

4. **Read off the possible sizes.** Thus the sizes are **$1,3,4,6,12$**. If a convention calls the empty action transitively acted on by vacuity, it adds $0$; an action consisting of a single orbit is nonempty.
