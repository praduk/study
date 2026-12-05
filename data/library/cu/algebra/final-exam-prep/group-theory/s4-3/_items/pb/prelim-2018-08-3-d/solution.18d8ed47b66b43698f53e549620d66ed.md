**Strategy.** Label the letters cyclically and translate the given transposition around the cycle. Look for neighboring swaps in a suitable ordering of all five letters.

1. **Conjugate the given transposition.** Identify the five letters with $\Z/5\Z$ so the given 5-cycle $r$ adds one. If the transposition is $(a\,b)$, its conjugates by $r^k$ are $(a+k\,\,b+k)$ by @cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes.

2. **Find an ordering of the letters.** Put $d=b-a\ne0$. The list $a,a+d,a+2d,a+3d,a+4d$ covers every letter since every nonzero class generates the additive group of prime order (@[subgroups of cyclic groups]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups). Every swap of neighbors in this list is among the conjugates.

3. **Generate every transposition.** These swaps generate all transpositions: along a path, conjugating $(u\,v)$ by $(v\,w)$ gives $(u\,w)$, so extend by one edge at a time. Every permutation is a product of transpositions (@cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations, @cu:algebra:final-exam-prep:group-theory:s3-5:th:cycle-sign). Thus $G=S_5$.
