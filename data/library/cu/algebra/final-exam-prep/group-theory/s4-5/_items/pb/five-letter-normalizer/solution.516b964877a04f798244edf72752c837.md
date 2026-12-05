**(i) Count the subgroups first.** Since $|S_5|=5!=120$, a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language for $p=5$ has order five. By @[element orders in a cycle decomposition]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order, the elements of order five are exactly the five-cycles. Start each cycle at $1$ and order the remaining four letters. This gives $4!=24$ cycles.

Every subgroup of order five has four generators by @[groups of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. Each generator determines its subgroup. Hence $n_5=24/4=6$. The normalizer index in the @[Sylow counts]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $|N_{S_5}(P)|=120/6=20$.

**(ii) Build two normalizing permutations.** Label $1,2,3,4,5$ by residues $0,1,2,3,4$ modulo five in that order. Then $r=(12345)$ acts by $x\mapsto x+1$. Let $s$ act by $x\mapsto 2x$, so $s=(2\,3\,5\,4)$ in the original labels. Since $srs^{-1}=r^2$ and $r^2$ generates $P$, both $r$ and $s$ lie in the @[normalizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer.

**Check the size.** The twenty maps $r^is^j:x\mapsto 2^jx+i$, with $0\le i<5$ and $0\le j<4$, are distinct. The value at zero gives $i$, and the value at one then gives $2^j$. Thus $\langle r,s\rangle$ already has all twenty elements of the normalizer.
