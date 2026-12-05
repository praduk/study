**Strategy.** Start with the common Sylow subgroup and conjugate it. For the second claim compare the sizes of the same orbit under two groups of coprime orders.

1. **Compare the two Sylow sets.** (a) Choose a common $P$. Every Sylow subgroup of $G$ is conjugate to $P$, hence lies in the normal factor $U$ (@[the internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split, @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy). Since $P$ already has the full $p$-part of both orders, every subgroup of this order in either set lies in the other.

2. **Apply both orbit counts.** (b) By (a) the two Sylow sets coincide, so $Q$ may be viewed in either. Write $n=|\Syl_p(U)|$. The transitive $U$-conjugation action gives $n\mid |U|$. If $H$ also acts transitively, orbit-stabilizer gives $n\mid |H|$ (@[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits), hence $n=1$ by coprimality.

3. **Prove the reverse implication.** Its unique member is normal in $U$ by @[the Sylow uniqueness criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Conversely, a normal Sylow subgroup of $U$ is the only one; $H$ preserves this singleton by normality of $U$ and conjugation, so its action is transitive.
