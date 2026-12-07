### Use one free generator to produce a two-element quotient

Let $B$ be a @[free basis]cu:algebra:final-exam-prep:group-theory:s6-3:df:free-language of $F$. Since $F$ is nontrivial, $B$ is nonempty: the empty basis would allow only the empty word. Choose one generator $b\in B$. In additive notation for $C_2=\Z/2\Z$, assign $b$ the value $1$ and every other basis element the value $0$.

The @[universal property of a free group]cu:algebra:final-exam-prep:group-theory:s6-3:th:free-universal extends this assignment to a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms $\varphi:F\to C_2$. Concretely, it counts the @[total exponent]cu:algebra:final-exam-prep:group-theory:s6-3:df:reduced-word of $b$ in a word modulo two. Cancelling a generator with its inverse does not change the count, and concatenating words adds their counts. The map is onto because the identity has value $0$ and $b$ has value $1$.

### The kernel gives the required subgroup

Let $K=\ker\varphi$, the words with even total exponent of $b$. This is a @[proper subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup because $b\notin K$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives $F/K\cong C_2$, so $[F:K]=2$. Explicitly, words of even exponent form $K$ and words of odd exponent form the other coset $bK$: for an odd word $w$, the word $b^{-1}w$ has even exponent. Thus the @[index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index is finite whether the free basis is finite or infinite.
