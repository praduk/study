**Strategy.** Choose the largest prime and place a hypothetical proper normalizer in a maximal subgroup. Use the coset action to force normality and pass to a smaller quotient.

1. **Choose the largest prime.** (a) For $G\ne1$ choose its largest prime divisor $p$ and $P\in\Syl_p(G)$. If $N_G(P)<G$, put it in a @[maximal subgroup]cu:algebra:final-exam-prep:group-theory:s6-1:df:maximal-subgroup $M$ (choose one of greatest order among proper overgroups). By assumption $[G:M]=q$ is prime. Since $P\le M$, $q\ne p$, so $q<p$ (@[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange).

2. **Use the small coset action.** The action on the $q$ cosets of $M$ has kernel $K\le M$ (@cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action). The image of $P$ has order dividing both a power of $p$ and $q!$, hence is trivial. Thus $P\le K$ and $P$ is Sylow in $K$.

3. **Apply Frattini’s argument.** The Frattini argument @cu:algebra:final-exam-prep:group-theory:s6-1:th:frattini now gives $G=K N_G(P)\subseteq M$, impossible. Therefore $P\trianglelefteq G$. For $G=1$ there is no prime divisor; if Sylow groups are defined for arbitrary primes, the trivial subgroup is Sylow for each.

4. **Pass to a quotient.** (b) Induct on $|G|$, with the trivial group solvable. Every maximal subgroup of $G/P$ lifts to one of $G$ of the same index by @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso. Thus $G/P$ is solvable by induction.

5. **Lift solvability.** The $p$-group $P$ is solvable: repeatedly pass to the quotient by its nontrivial abelian center (@cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p), applying induction on its order and @cu:algebra:final-exam-prep:group-theory:s3-4:th:solvable-extension. The same extension theorem applied to $P\trianglelefteq G$ proves the result.
