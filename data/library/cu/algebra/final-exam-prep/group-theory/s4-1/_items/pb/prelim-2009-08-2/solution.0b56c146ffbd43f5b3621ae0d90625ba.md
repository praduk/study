**Strategy.** Normalize the first coordinate. Commutativity makes its stabilizer fix the whole transitive orbit, so second coordinates distinguish pairs.

1. **Normalize one coordinate.** For a nonempty transitive $X$, fix $x\in X$. Every orbit in $X\times X$ meets $\{x\}\times X$ by transitivity on the first coordinate.

2. **Identify the orbit representatives.** If $gx=x$, then $g(hx)=h(gx)=hx$ for all $h\in G$ by commutativity. Thus $g$ fixes **every** second coordinate. The $|X|$ pairs $(x,y)$ represent distinct orbits, exactly one per orbit. This proves (a) without finiteness of $G$. See @[group actions]cu:algebra:final-exam-prep:group-theory:s1-7:df:actions and @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits.

3. **Sum over the original orbits.** For (b), partition $X$ into its orbits $O_i$. Each $O_i\times O_i$ is invariant and contributes exactly $|O_i|$ orbits by (a). Orbits in these disjoint squares already number $\sum_i|O_i|=|X|$; off-diagonal rectangles can add more. For $X=\varnothing$ the conclusion holds directly.
