**Strategy.** Construct the small surjections explicitly. For larger degrees, intersect the proposed kernel with the simple alternating group and compare orders.

1. **Handle the two smallest degrees.** (i) For $n=2$ the target is trivial. For $n=3$ use the sign map onto $C_2\cong S_2$ (@[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map).

2. **Act on three pairings.** For $n=4$ act on the three partitions $12|34,\ 13|24,\ 14|23$. The permutations $(12)$ and $(13)$ induce two distinct transpositions on this set. Their product is a 3-cycle and together they generate $S_3$ (@cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations, @cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation).

3. **Bound the kernel in higher degree.** (ii) A surjection would have kernel $K$ of order $n!/(n-1)!=n$ by @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. Its intersection with $A_n$ is normal in $A_n$ and has order at most $n<n!/2$, so is trivial by @cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating. Thus the sign map restricted to $K$ is injective, giving $n=|K|\le2$, impossible.
