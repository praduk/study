Let $L_k$ denote the left-associated product of a block of $k$ letters. Concatenating $L_i$ and $L_j$ on consecutive blocks gives $L_{i+j}$: @[induct on]cu:algebra:final-exam-prep:th:induction $j$, using @[associativity]cu:algebra:final-exam-prep:group-theory:s1-1:df:binary-operation in @[group axioms]cu:algebra:final-exam-prep:group-theory:s1-1:df:group to remove the last letter.

Now induct on $n$. The final operation of any parenthesization joins two shorter parenthesized blocks, which equal their left-associated products by induction. The concatenation result gives $L_n$.
