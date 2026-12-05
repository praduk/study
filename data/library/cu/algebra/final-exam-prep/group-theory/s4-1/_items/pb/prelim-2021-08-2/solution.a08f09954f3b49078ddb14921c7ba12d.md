**Strategy.** Find explicit automorphisms taking a vertex or edge to a fixed representative, then compare the two orbit sizes.

1. **Move vertices.** **(a)** Add a fixed binary vector coordinatewise modulo two. This preserves the set of differing coordinates and translates any chosen vertex to zero. Any permutation of coordinates preserves adjacency as well.

2. **Move edges.** An edge can first be translated to $\{0,e_i\}$, where $e_i$ is the vector with its sole $1$ in position $i$. A coordinate permutation then carries it to $\{0,e_1\}$. Each set thus forms one @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit.

3. **Count the two orbits.** **(b)** The existence of the given edge implies $n\ge1$. There are $2^n$ vertices, each incident to $n$ edges; counting the two endpoints of every edge gives $n2^{n-1}$ edges.

4. **Compare stabilizers.** By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, $|P|=|\Aut(H)|/2^n$ and $|Q|=|\Aut(H)|/(n2^{n-1})$. Hence $|P|/|Q|=n/2$: $Q$ is larger at $n=1$, their orders agree at $n=2$, and $P$ is larger for $n>2$.
