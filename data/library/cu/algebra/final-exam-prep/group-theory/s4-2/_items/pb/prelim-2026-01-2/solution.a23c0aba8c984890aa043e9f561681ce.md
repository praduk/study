**Strategy.** Move one point to another to compare stabilizers. Then use faithfulness, and test cyclicity on the double transpositions on four letters.

1. **Transport a point stabilizer.** **(a)** For $x,y$ choose $g$ with $gx=y$ @[by transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. Then $h$ fixes $x$ if and only if $ghg^{-1}$ fixes $y$. Thus $G_y=gG_xg^{-1}$ by the @[stabilizer definition]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer.

2. **Determine the common stabilizer.** **(b)** Abelianity makes conjugate subgroups equal, so all point stabilizers coincide. An element of this common stabilizer fixes every point, and is the identity since it is literally a permutation in $S_n$. By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, $|G|=|Gx|\,|G_x|=n$.

3. **Test the cyclicity assertion.** **(c)** Take $n=4$ and the subgroup consisting of the identity and $(12)(34),(13)(24),(14)(23)$. The product of two distinct displayed involutions, in either order, is the third, so this is an abelian subgroup. The orbit of $1$ contains all four points. Each nonidentity element has order two by @[disjoint cycle orders]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order, so none generates the group of four.
