**Strategy.** Test subgroup products on two different reflections in the smallest nonabelian symmetric group. For the matrix action, let each element permute a basis indexed by the group.

1. **Test subgroup products.** (a) False. In $S_3$ take $H=\langle(12)\rangle$ and $K=\langle(23)\rangle$. Their intersection is trivial, so each product set has $2\cdot2=4$ elements by @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size. Neither can be a subgroup since $4\nmid6$ (@[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange).

2. **Define a matrix for each element.** (b) True. Index a basis of $\C^{|G|}$ by the elements of $G$. Put $T_g e_h=e_{gh}$ and extend linearly. This permutes the basis and has inverse $T_{g^{-1}}$, so $T_g\in\mathrm{GL}_{|G|}(\C)$ (@[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups).

3. **Check the action is faithful.** On each basis vector $T_gT_k=T_{gk}$. If $T_g$ is the identity, evaluate at $e_1$ to get $g=1$. This is the left regular action from @[Cayley’s embedding theorem]cu:algebra:final-exam-prep:group-theory:s4-2:th:cayley expressed by permutation matrices.
