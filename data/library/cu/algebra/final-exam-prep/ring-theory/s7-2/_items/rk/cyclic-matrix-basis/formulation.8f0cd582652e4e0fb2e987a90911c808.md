For a monic $d(t)=t^m+c_{m-1}t^{m-1}+\cdots+c_0\in K[t]$ of degree $m\ge1$, the companion matrix $C(d)$ sends $e_i$ to $e_{i+1}$ for $1\le i<m$ and sends $e_m$ to $-\sum_{j=0}^{m-1}c_j e_{j+1}$. The (nonconstant) invariant factors in the rational canonical form of a matrix are the monic polynomials labeling its companion blocks, listed so each divides the next.

In particular the statement that a matrix has just one invariant factor means there is a basis in which its entire matrix is a single companion block. This given hypothesis is all that the centralizer problem requires.

Use the @[cyclic vector of a matrix]cu:algebra:final-exam-prep:ring-theory:s7-2:df:cyclic-vector definition. In a single companion block the first basis vector is cyclic, by its shift rule. Conversely, in a cyclic basis the first $n-1$ columns have exactly this shift form. Expressing $A^nv=-\sum_{j=0}^{n-1}c_jA^jv$ supplies the last companion column. This proves the equivalence with a cyclic basis and gives the annihilating polynomial explicitly: $d(A)v=0$, and $d(A)$ commutes with $A$, so it vanishes on the whole basis.

See @[extension of an independent family to a basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:basis-extension and @[Matrix ring]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-ring.

The @[ring centralizer]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer of $A$ is $\{B\in M_n(K):AB=BA\}$, closed under sums, additive inverses and products by distributivity and associativity. Every polynomial $p(A)$ belongs to it by associativity. The useful converse test is to compare two commuting matrices on a cyclic vector: agreement on $v$ implies agreement on each $A^jv$, hence equality.
