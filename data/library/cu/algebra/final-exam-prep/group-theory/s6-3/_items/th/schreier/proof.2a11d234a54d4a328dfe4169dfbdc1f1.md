1. **Choose tree paths.** Words give paths from the root $H$ to every vertex. For each other vertex choose a parent edge to a vertex one step closer to the root. These edges are connected and acyclic: a vertex furthest from the root in a proposed cycle would require two distinct parent edges. For an infinite graph use @[the axiom of choice]math:set:axiom-choice:ax:choice. Write $t_v$ for the label of the tree path from $H$ to $v$.

2. **Form loops.** For each original nontree edge $e:v\to w$ labeled $s$, let $b_e=t_vst_w^{-1}$. Its path returns to the root, so $b_e\in H$. The same expression reduces to the empty word for a tree edge. Reversing traversal inverts it.

3. **Show generation.** An element of $H$ labels a based closed walk. Insert a path back to the root and out again between every two consecutive steps. The word now factors into the elements $b_e$ and their inverses.

4. **Show independence.** Record only the oriented nontree edges of a closed walk and reduce the resulting word. Traversing an edge and immediately its inverse contributes either nothing or an inverse pair. Thus @[free reduction]cu:algebra:final-exam-prep:group-theory:s6-3:th:word-reduction makes the record well-defined on $H$, and concatenation makes it a homomorphism to the free group on those edges. It sends each $b_e$ to its own letter, so no nonempty reduced word in them is the identity.
