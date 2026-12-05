**Strategy.** Use the Sylow congruence for 13 to split the solvability argument into a prime-order normal subgroup and a prime-power quotient.

1. **Find the normal Sylow subgroup.** The Sylow count $n_{13}\mid8$, $n_{13}\equiv1\pmod{13}$ forces $n_{13}=1$, so $P\cong C_{13}$ is normal by @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow and @[the Sylow uniqueness criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Its quotient has order eight by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

2. **Prove solvability of the prime-power quotient.** Every finite $p$-group is solvable: its center is nontrivial by @cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p; induct on the order, applying @cu:algebra:final-exam-prep:group-theory:s3-4:th:solvable-extension to the abelian center and the smaller quotient (and start with the trivial group).

3. **Apply the extension theorem.** Thus both $P$ and $G/P$ are solvable. One more application of the extension theorem gives solvability of $G$.
