### Which orders can a subgroup have?

The @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group $S_3$ has $3!=6$ elements. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, the order of any @[subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup @[divides]cu:algebra:final-exam-prep:df:divides six. A proper nontrivial subgroup must therefore have @[order two]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order or three. Each is a @[group of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group, so any of its nonidentity elements generates it. We can find all such subgroups by listing the possible @[generators]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic.

### List the generators and identify repetitions

The @[disjoint cycles]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-decomposition on three letters give exactly three @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation and two $3$-cycles besides the identity. A transposition exchanges two letters, so applying it twice returns both. Each generates a group consisting of $1$ and that particular transposition. Distinct transpositions therefore give distinct two-element groups.

$$
\{1,(12)\},\qquad \{1,(13)\},\qquad \{1,(23)\}.
$$

The two $3$-cycles give just one more subgroup. Indeed, $(123)^2=(132)$ and $(123)^3=1$, so

$$
\langle(123)\rangle=\{1,(123),(132)\}=\langle(132)\rangle.
$$

These four subgroups exhaust the subgroup part of the question, since their generators account for every nonidentity @[permutation]cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations.
