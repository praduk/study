**Strategy.** Translate the first coordinate to the identity. Identify each resulting orbit with a copy of the regular action to read off the cycles.

1. **Count orbit representatives.** (a) Left multiplication by $h_1^{-1}$ gives each orbit a unique representative $(1,h_1^{-1}h_2,\ldots,h_1^{-1}h_k)$. Thus there are $|G|^{k-1}$ orbits including one when $k=1$ (@cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit).

2. **Identify the cycles on one orbit.** (b) Within each orbit, project to the first coordinate, a bijection to $G$ intertwining the action with left translation. Cycles of $g$ there are the right cosets $\langle g\rangle h$, and each has size $|\langle g\rangle|$ (@cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic, @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits).

3. **Count all cycles.** For finite $G$, if $d=|g|$, there are precisely $|G|^k/d$ cycles of length $d$ (@[disjoint cycle decomposition]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-decomposition). If $G$ is infinite the same description gives $|G|^{k-1}[G:\langle g\rangle]$ cycles; for $g$ of infinite order each cycle is indexed by $\Z$.
