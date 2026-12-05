**Strategy.** Exploit the unique involution of the quaternion group. A faithful action must have an orbit whose point stabilizer avoids that involution.

1. **Locate the involution.** In $Q_8$, the central element $-1$ is the unique involution, and every element other than $\pm1$ squares to $-1$ (@cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-model). Thus every nontrivial subgroup contains $-1$.

2. **Check which orbits it fixes.** In a permutation action, the stabilizers of points in an orbit are conjugate (@[conjugacy of stabilizers]cu:algebra:final-exam-prep:group-theory:s4-1:th:stabilizer-conjugacy). If the stabilizer is nontrivial then $-1$ fixes every point of that orbit since it is central. If all orbits had nontrivial stabilizers, $-1$ would act trivially everywhere and the action could not be faithful (@cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation).

3. **Determine the minimum degree.** Any faithful action must therefore have an orbit with trivial stabilizer, of size $8$ by orbit-stabilizer. Hence $n\ge8$. Left multiplication on $Q_8$ gives an embedding in $S_8$ by @[Cayley’s embedding theorem]cu:algebra:final-exam-prep:group-theory:s4-2:th:cayley, attaining the bound.
