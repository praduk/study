**Strategy.** Enlarge a maximal counterexample using a pair of witnesses to failure of primality.

**Choose a maximal counterexample.** If the claim fails, choose a maximal counterexample $I$ under inclusion. The ascending chain argument in @cu:algebra:final-exam-prep:ring-theory:s7-4:rk:early-acc-ideals ensures such a choice: if no counterexample were maximal one could successively choose strictly larger ones indefinitely. If $I$ were prime, the one-term list $I$ would work.

Hence there are $a,b\notin I$ with $ab\in I$, by @[the prime ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal.

**Factor through larger ideals.** The ideals $J=I+(a)$ and $K=I+(b)$ strictly contain $I$ and satisfy $JK\subseteq I$ by expansion (@[ideal sums and products]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations). They are proper: if $J=R$ then $K=JK\subseteq I$ despite $b\in K\setminus I$, and likewise for $K$. By maximality each has a list of prime ideals above it whose product lies inside it. Concatenate the two lists. Every prime in them contains $I$, and their product lies in $JK\subseteq I$.

This contradicts the choice of $I$ and proves the claim.
