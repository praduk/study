**The residue map.** Each component is a ring map. An element maps to the zero tuple precisely when it belongs to every ideal. For each $i$ and $j\ne i$ choose $b_{ij}\in I_j$ congruent to $1$ modulo $I_i$ using @[pairwise comaximality]cu:algebra:final-exam-prep:ring-theory:s7-6:df:comaximal-products. Then $e_i=\prod_{j\ne i}b_{ij}$ gives the tuple with a single $1$ at $i$, so $\sum r_i e_i$ lifts arbitrary residues.

**The ideal product.** For two ideals take $a+b=1$ with $a\in A,b\in B$. Every $x\in A\cap B$ equals $xa+xb\in AB$; the reverse containment follows from @[ideal multiplication]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations. The product $\prod_{j<k}I_j$ is comaximal with $I_k$ because $e_k$ belongs to that product and is $1$ modulo $I_k$. Induction proves the equality for all $k$. Apply @[the first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso.

Coprime integer powers are comaximal by @[Bézout’s identity for integers]math:num:divisibility:th:bezout-euclid, and a tuple is a unit exactly when each coordinate is.

For $p$ prime, the units modulo $p^a$ are exactly the classes not divisible by $p$, by the integer Bézout identity above. There are $p^a-p^{a-1}$ such classes. Taking the order of the product of unit groups gives the formula for $\varphi(n)$. Coprime inputs have disjoint prime factors, and $\varphi(1)=1$.
