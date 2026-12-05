1. **Nilpotence gives the normalizer condition.** Apply @[the normalizer condition for nilpotent groups]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-normalizer-condition.

2. **The condition forces normal Sylow subgroups.** For Sylow $P$, let $N=N_G(P)$. Then $P$ is unique Sylow in $N$, hence characteristic there by @[Sylow uniqueness]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Each element of $N_G(N)$ preserves $P$, so $N_G(N)=N$. The condition forces $N=G$.

3. **Build the product.** Normal Sylow subgroups have pairwise coprime orders. Adding factors one at a time, their intersections with the preceding product are trivial. The @[internal direct-product criterion]cu:algebra:final-exam-prep:group-theory:s5-4:th:internal-product identifies their product with $G$ by its order.

4. **Recover nilpotence.** Each finite $p$-group is nilpotent by @[the prime-power class bound]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-p. The center of a direct product is the product of centers by coordinatewise commutation. Taking successive central quotients therefore gives a finite central series for the product.
