### Detect conjugation by acting on each small class

For each @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy $C$ of $G$, conjugation gives a permutation of $C$. Collect these actions in the @[direct product]cu:algebra:final-exam-prep:group-theory:s1-1:df:coordinate-product of the @[symmetric groups]cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations on the classes. This gives a single @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms

$$
\rho:G\longrightarrow\prod_C \Sym(C),\qquad
\rho(g)_C(x)=gxg^{-1}\quad(x\in C).
$$

It preserves multiplication because conjugating by $gh$ means first conjugating by $h$ and then by $g$. Its kernel consists of the elements fixing every member of every class. As the classes cover $G$, this says $gxg^{-1}=x$ for every $x\in G$, exactly $g\in Z(G)$. By the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, $G/Z(G)$ is @[isomorphic]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism to the image.

### Why the ambient permutation groups are solvable

Each $C$ has at most four elements, so its @[permutation group]cu:algebra:final-exam-prep:group-theory:s4-1:df:action-language embeds in $S_4$ by fixing the unused letters. Recall that @[solvability]cu:algebra:final-exam-prep:group-theory:s3-4:df:solvability means having a finite subnormal series with @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group quotients. For $S_4$, use

$$
1\trianglelefteq V_4\trianglelefteq A_4\trianglelefteq S_4,
$$

where $V_4$ consists of the identity and the three double @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation. Each @[double transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation squares to $1$, and multiplying two different ones in either order gives the third. Thus $V_4$ is an abelian subgroup. Conjugation @[relabels cycles]cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes, so it preserves $V_4$. The group $A_4$ is normal as the kernel of @[sign]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map. The three successive quotients are $V_4$, a @[group of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order $12/4=3$, and a group of order $24/12=2$. The first is abelian by the multiplication in $V_4$ above. The other two are abelian because groups of prime order are @[cyclic]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. If simple factors are desired, inserting $\langle(12)(34)\rangle$ between $1$ and $V_4$ refines the first step into two factors of order two.

### Pass from the product to $G$

There are finitely many classes, say $r$, since $G$ is finite. Taking the above series in every coordinate gives a series for $(S_4)^r$ whose successive quotients are products of abelian groups. They are abelian because multiplication is coordinatewise. A subgroup $B$ of this product inherits a series by intersecting it with each term. Indeed, for successive terms $U\trianglelefteq V$, the map $B\cap V\to V/U$ has kernel $B\cap U$. Its image is a subgroup of an abelian group, so $(B\cap V)/(B\cap U)$ is abelian.

Apply this to $B=\rho(G)$. We obtain that $G/Z(G)\cong B$ is solvable. The @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center is abelian and hence solvable itself. By the @[solvable extension theorem]cu:algebra:final-exam-prep:group-theory:s3-4:th:solvable-extension, $G$ is solvable. Concretely, take inverse images in $G$ of the terms of the series for $G/Z(G)$. The first inverse image is $Z(G)$, the last is $G$, and successive quotients are unchanged because the quotient map has the same kernel $Z(G)$ throughout. Prepending $1\trianglelefteq Z(G)$ supplies the remaining abelian factor.
