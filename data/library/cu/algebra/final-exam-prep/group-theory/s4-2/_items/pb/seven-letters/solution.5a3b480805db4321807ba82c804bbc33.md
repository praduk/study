### (a) A cyclic factor of order four and one of order two

Take $r=(1234)$ and $s=(56)$ in $S_7$. They commute because they move disjoint sets of letters. Thus $(i,j)\mapsto r^i s^j$ respects addition from $\Z/4\Z\times\Z/2\Z$ onto the generated subgroup. If $r^i s^j=1$, restricting to the first four letters forces $4\mid i$, and restricting to letters $5,6$ forces $2\mid j$. The kernel is trivial, so the subgroup is the required @[direct product]cu:algebra:final-exam-prep:group-theory:s1-1:df:coordinate-product.

### (b) Three independent factors of order two

Choose $(12),(34),(56)$. These disjoint swaps commute and each squares to the identity. In a product with exponents $0$ or $1$, the effect on each pair of letters determines the corresponding exponent. Hence the $2^3$ choices give distinct permutations, and multiplying adds the exponents modulo two. This gives $(\Z/2\Z)^3$.

### (c) The eight symmetries of a square

Number the square's vertices cyclically $1,2,3,4$. Take $r=(1234)$ and $s=(13)$, fixing letters $5,6,7$. Here $r$ rotates the square and $s$ reflects it across the diagonal through vertices $2,4$. We have $srs^{-1}=(3214)=r^{-1}$. Using $sr=r^{-1}s$, any word in $r,s$ reduces to $r^i$ or $r^is$ with $0\le i<4$. The four powers of $r$ are distinct. None of them fixes exactly two square vertices, so $s\notin\langle r\rangle$. The four elements $r^is$ are distinct by right cancellation of $s$. If $r^is=r^j$ for any $i,j$, then $s=r^{j-i}$, which we just ruled out. Thus they form a second coset disjoint from the rotations, giving eight elements altogether. These are precisely the rotations and reflections in the @[dihedral normal form]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form for $D_8$.

### Why the other two groups cannot embed

An embedded $\Z/8\Z$ would contain a permutation of order eight. The @[order of a permutation]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order is the @[least common multiple]cu:algebra:final-exam-prep:th:gcd-lcm-exponents of its cycle lengths. To have a factor $2^3$ in that least common multiple, at least one cycle length must be divisible by eight. Seven letters cannot contain such a cycle.

For $Q_8$, every nontrivial subgroup contains $-1$, since each of $\pm i,\pm j,\pm k$ squares to $-1$ by the @[quaternion multiplication rules]cu:algebra:final-exam-prep:group-theory:s1-5:df:quaternions. In an action on seven letters each point has @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit size dividing eight by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits. It cannot have size eight, so its @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer has order greater than one. Thus *each* point stabilizer contains $-1$. This nonidentity element fixes all seven letters, making the action unfaithful. An @[embedding]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms would give a @[faithful action]cu:algebra:final-exam-prep:group-theory:s1-7:df:faithful-action, so none exists.
