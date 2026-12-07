### (i) The order of the normalizer

Since $5!=120=5\cdot24$, a @[Sylow 5-subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of $S_5$ has order five. To count these subgroups, first count their generators. A permutation of five letters has order five exactly when it is a $5$-cycle, by the @[cycle-order formula]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order. Write each such cycle starting at $1$. The other four letters can occur in any order, so there are $4!=24$ choices, with no repetitions.

Every nonidentity element of a @[group of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group generates it. Thus each subgroup contributes four generators, and no generator can count for two different subgroups. There are $24/4=6$ Sylow $5$-subgroups. They are all conjugate, and the @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer of $P$ @[under conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation is its @[normalizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer. The @[Sylow normalizer-index formula]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow therefore gives

$$
[S_5:N_{S_5}(P)]=6,\qquad |N_{S_5}(P)|=120/6=20.
$$

### (ii) Two generators when $r=(1\,2\,3\,4\,5)$ lies in $P$

Here $P=\langle r\rangle$. Label the five letters by $0,1,2,3,4$ in that order, with arithmetic modulo five. Now $r$ adds one. Let $s$ double a residue. Doubling takes $1\to2\to4\to3\to1$ and fixes $0$, so in the **original** letters $s=(2\,3\,5\,4)$. The identity $s(r(x))=2(x+1)=r^2(s(x))$ gives $srs^{-1}=r^2$. As $r^2$ also generates $P$, conjugation by $s$ preserves $P$.

We have found a subgroup $\langle r,s\rangle$ of the normalizer. It contains all maps

$$
r^is^j(x)=2^jx+i,\qquad 0\le i<5,\quad 0\le j<4.
$$

If two of these maps agree, their values at $0$ give $i=i'$. Their values at $1$ then give $2^j+i=2^{j'}+i$, so $2^j=2^{j'}$ modulo five. The multipliers $1,2,4,3$ are distinct modulo five, so $j=j'$. All $5\cdot4=20$ choices of $(i,j)$ therefore give different elements of the subgroup. By (i) it is the whole normalizer.
