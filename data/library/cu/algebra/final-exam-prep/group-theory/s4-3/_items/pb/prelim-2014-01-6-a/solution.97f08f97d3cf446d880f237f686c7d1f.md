### Verify the three properties of an equivalence relation

Every $a$ satisfies $a\sim a$ by the equality clause. Symmetry follows because $(a\,b)$ and $(b\,a)$ are the same permutation. For transitivity suppose $a\sim b$ and $b\sim c$. If $a=b$ or $b=c$, one of the hypotheses already gives $a\sim c$. The case $a=c$ follows from reflexivity. It remains to consider three distinct letters.

Then $(a\,b),(b\,c)\in G$. A subgroup is closed under products and inverses, so it contains

$$
(a\,b)(b\,c)(a\,b)^{-1}=(a\,c).
$$

Indeed, @[conjugating a cycle relabels its letters]cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes, so here $b$ becomes $a$ and $c$ stays $c$. Thus $a\sim c$. These are precisely the three requirements of an @[equivalence relation]cu:algebra:final-exam-prep:df:equivalence.

### Carry one entire class onto another

For any $g\in G$, the same formula gives $g(a\,b)g^{-1}=(g(a)\,g(b))$. Hence $a\sim b$ implies $g(a)\sim g(b)$, including when $a=b$. Applying this implication to $g^{-1}$ gives the converse. If $[a]$ denotes the equivalence class of $a$, the forward implication gives $g([a])\subseteq[g(a)]$. For each $c\in[g(a)]$, applying $g^{-1}$ gives $g^{-1}(c)\in[a]$. Hence the restriction of $g$ maps $[a]$ bijectively onto $[g(a)]$.

For any two classes, choose representatives $a,c$. Under the @[transitivity hypothesis]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action, some $g\in G$ satisfies $g(a)=c$. The bijection just proved now gives $|[a]|=|[c]|$, as required.
