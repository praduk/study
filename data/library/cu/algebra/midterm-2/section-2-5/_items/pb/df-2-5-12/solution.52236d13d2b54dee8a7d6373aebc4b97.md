**Step 1: locate the subgroups of order 2.** Every element is uniquely $a^i b^j$ with $i\in\{0,1\}$ and $0\le j<4$. Since $(a^i b^j)^2=b^{2j}$, an element has order dividing $2$ precisely when $j$ is even. The three nonidentity involutions are $a,b^2,ab^2$. Thus the order-$2$ subgroups are

$$
X=\langle a\rangle,\qquad Y=\langle b^2\rangle,\qquad Z=\langle ab^2\rangle.
$$

Each has exactly one nonidentity element, so these subgroups are distinct.

**Step 2: determine the containment edges.** Put $V=\langle a,b^2\rangle$, $B=\langle b\rangle$, and $D=\langle ab\rangle$. The subgroup $V$ contains $X,Y,Z$. The cyclic group $B$ has the unique subgroup $Y$ of order $2$. Since $(ab)^2=b^2$, the cyclic group $D$ also has unique order-$2$ subgroup $Y$.

**The complete Hasse diagram** is given below. Higher vertices are larger subgroups, and each line is a cover relation. There are eight vertices in total. Its edge list, useful for checking the drawing, is: $A$ covers $V,B,D$; $V$ covers $X,Y,Z$; $B,D$ each cover $Y$; and $X,Y,Z$ each cover $1$.

**Step 3: completeness.** Every proper subgroup is contained in $V,B$, or $D$ by hypothesis. The @[cyclic subgroup theorem]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups exhausts the subgroups of $B,D$. In $V=\{1,a,b^2,ab^2\}$ any two distinct nonidentity elements generate $V$, since their product is the third. Its only proper nontrivial subgroups are therefore $X,Y,Z$.

![Complete subgroup lattice for 2.5.12 — Subgroup lattice of C₂ × C₄](/media/5f96f3c7c5bea64d2746bf4565750c89f1a887159fc8e101ac015d4778dc0e13.png#width=100&invert=lightness)

**Uses** · @[subgroup lattices]cu:algebra:final-exam-prep:group-theory:s2-5:df:lattice · @[group axioms and element order]cu:algebra:final-exam-prep:group-theory:s1-1:df:group
