### (i) Surjections for $n=2,3,4$

For $n=2$ the target $S_1$ has just its identity, so the constant map onto it suffices. For $n=3$ the @[sign map]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map takes both values $1,-1$ because the identity is even and a @[transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation is odd. Identifying the order-two sign group with $S_2$ gives the desired surjection.

For $n=4$, consider the three ways to partition the four letters into pairs:

$$
A=12|34,\qquad B=13|24,\qquad C=14|23.
$$

Here $12|34$ means the unordered pair of sets $\{\{1,2\},\{3,4\}\}$. Relabeling by an element of $S_4$ permutes $A,B,C$, giving an @[action homomorphism]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation into $S_3$. Specifically $(1\,2)$ fixes $A$ and exchanges $B,C$, while $(1\,3)$ fixes $B$ and exchanges $A,C$. The two image transpositions generate $S_3$. Indeed, conjugating one by the other gives the third transposition, and the products in the two possible orders give the two three-cycles. Together with the identity these are all six permutations.

### (ii) An obstruction for $n\ge5$

Suppose $\pi:S_n\to S_{n-1}$ were onto. By the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso its kernel $K$ would have order $n!/(n-1)!=n$. The intersection $K\cap A_n$ is normal in $A_n$, because conjugation by an element of $A_n$ preserves both $A_n$ and the kernel $K$. Its order is at most $n$, whereas $|A_n|=n!/2>n$ for $n\ge5$. Thus it is a proper normal subgroup of the @[simple group Aₙ]cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating, forcing $K\cap A_n=\{1\}$.

Now restrict sign to $K$. Its kernel is exactly $K\cap A_n$, so it is injective. That would put $n$ distinct elements into the two-element sign group, impossible for $n\ge5$. Thus none of the proposed surjections exists in this range.
