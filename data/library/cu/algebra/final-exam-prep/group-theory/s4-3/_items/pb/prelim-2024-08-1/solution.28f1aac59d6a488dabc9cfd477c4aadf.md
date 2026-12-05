**Strategy.** Use the class equation for a lower bound on the center. Test the larger candidate using the quotient by the center.

1. **Bound the center from below.** **(a)** In the @[class equation]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-eqn the singleton conjugacy classes are precisely the central elements; each other class has size a power of $p$ greater than one. Thus $|Z(G)|\equiv |G|\equiv0\pmod p$. It contains the identity, so its size is at least $p$.

2. **List the remaining orders.** **(b)** By @[Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, the only competing sizes are $p^2$ and $p^3$. The latter makes $G$ abelian.

3. **Exclude a cyclic central quotient.** If $|Z(G)|=p^2$, then $G/Z(G)$ has prime order and is @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups because any nonidentity element generates it by Lagrange. If $aZ(G)$ is a generator, every element is $a^i z$ with $z$ central, and all such elements commute. This contradicts noncommutativity and leaves $|Z(G)|=p$. This is the @[cyclic central-quotient criterion]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclic-central-quotient.
