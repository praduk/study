**Strategy.** Use the Sylow five-subgroups to force an embedding into the alternating group on six letters. The resulting subgroup index supplies a second, impossible action.

1. **Count the Sylow five-subgroups.** Suppose $G$ were simple of that order. Its number of Sylow $5$-subgroups is $1$ mod five and divides $24$; the only possibilities are $1,6$. The first is excluded by normality, the second gives a nontrivial transitive conjugation action on six objects by @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow and @[the Sylow uniqueness criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal.

2. **Embed the group using sign.** Simplicity forces a faithful homomorphism to $S_6$. Its composite with sign is trivial, since no nontrivial homomorphism $G\to C_2$ can be injective. Thus $G$ embeds in $A_6$ by @[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map.

3. **Exclude the resulting index.** Its image would have index $360/120=3$. But a subgroup of index three in $A_6$ gives a nontrivial coset action $A_6\to S_3$ by @cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action. This would have to be injective by the simplicity of $A_6$ (@cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating), impossible since $360>6$. This contradiction eliminates $G$.
