### Construct a quotient measuring the difference between the two images

Put $K=\theta(G)$ and $L=\theta(N)$. Conjugating $\theta(n)\in L$ by $\theta(g)\in K$ gives $\theta(gng^{-1})$, which lies in $L$ because $N$ is normal. Applying this also to $g^{-1}$ proves $L\trianglelefteq K$. It suffices to show $K/L=1$, since that is equivalent to $K=L$.

Define a map

$$
f:G/N\longrightarrow K/L,\qquad gN\longmapsto \theta(g)L.
$$

If $g'=gn$ with $n\in N$, then $\theta(g')=\theta(g)\theta(n)$ belongs to the same coset, so the choice of representative is immaterial. The map preserves products since $\theta$ does, and it is onto since every member of $K$ is some $\theta(g)$.

### Why the quotient is both perfect and solvable

The statement $[G/N,G/N]=G/N$ means the source is @[perfect]cu:algebra:final-exam-prep:group-theory:s5-4:df:perfect-group. A @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms carries each @[commutator]cu:algebra:final-exam-prep:group-theory:s5-4:df:commutators to the commutator of the images. Thus every element of the image, being the image of a product of commutators and their inverses, belongs to the @[commutator subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:derived-subgroup of $K/L$. By surjectivity this accounts for every element of $K/L$, so that group is also perfect.

On the other hand $K\le H$ with $H$ @[solvable]cu:algebra:final-exam-prep:group-theory:s3-4:df:solvability. By @[closure of solvability under subgroups and quotients]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-subgroup-image, both $K$ and $K/L$ are solvable. The @[derived-series criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:solvable-series says the successive commutator subgroups of a solvable group eventually reach $1$. For a perfect group every step gives the original group again. Both properties can hold only if $K/L=1$. Consequently $\theta(G)=\theta(N)$.
