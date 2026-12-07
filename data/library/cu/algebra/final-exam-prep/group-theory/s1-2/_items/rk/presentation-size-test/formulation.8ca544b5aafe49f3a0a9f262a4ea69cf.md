A **normal form** is a designated expression for an element. A list gives unique normal forms when each element is represented exactly once.

Use the following steps to verify a proposed @[presentation]cu:algebra:final-exam-prep:group-theory:s1-2:df:presentation $G=\langle S\mid R\rangle$ for a finite @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group $H$.

1. Construct a mapping of @[generators]cu:algebra:final-exam-prep:group-theory:s1-1:df:subgroups-and-generators of $G$ to $H$ and verify the relations hold after the mapping.  This induces a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-2:th:word-evaluation $\phi:G\to H$.
2. If its image contains a generating set of $H$, it is @[surjective]cu:algebra:final-exam-prep:df:surjective-map. Every product of those generators and their inverses is the image of a word.
3. If the orders of $G$ and $H$ are the same, @[the equal-size criterion]cu:algebra:final-exam-prep:th:finite-bijection makes the surjection bijective. Then $\phi$ is an isomorphism. It suffices to reduce every word to one of at most $|H|$ candidate forms: surjectivity already gives at least $|H|$ elements.
