### (a) Move any vertex or edge to a fixed example

View a binary sequence as a vector with entries in $\F_2$. For a fixed vector $a$, the map $x\mapsto x+a$ flips the same bits in every sequence. It preserves which coordinates of two sequences differ, hence preserves @[adjacency]cu:algebra:final-exam-prep:group-theory:s4-1:df:graphs-and-symmetries. It is its own inverse, so it is a graph automorphism. Choosing $a=x$ sends $x$ to the all-zero vector. Thus all vertices lie in one @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit.

For an edge $\{x,y\}$, let $i$ be the unique coordinate where its endpoints differ. Translation by $x$ takes the edge to $\{0,e_i\}$, where $e_i$ is $1$ only at position $i$. Permuting coordinates also preserves adjacency and is invertible. A coordinate permutation carrying $i$ to $1$ therefore sends this edge to $\{0,e_1\}$. All edges lie in one orbit as well.

### (b) Compare the orders of the stabilizers

Write $A=\Aut(H)$. There are $2^n$ vertices, and each vertex belongs to $n$ edges because any one bit may be flipped. Counting pairs consisting of an edge and one endpoint gives $n2^n$ pairs. Each unordered edge is counted twice, so there are $n2^{n-1}$ edges.

By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits for the two @[transitive actions]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action,

$$
|P|=\frac{|A|}{2^n},\qquad |Q|=\frac{|A|}{n2^{n-1}}.
$$

Divide the first expression by the second. The factor $|A|$ cancels, even though we did not compute it:

$$
\frac{|P|}{|Q|}
=\frac{|A|}{2^n}\cdot\frac{n2^{n-1}}{|A|}
=\frac{n2^{n-1}}{2^n}
=\frac n2.
$$

Thus **$Q$ is larger for $n=1$, they have equal order for $n=2$, and $P$ is larger for $n>2$**. Choosing an edge presupposes $n\ge1$.
