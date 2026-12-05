**Strategy.** Turn each problem into a faithful action on six points. Use sign to control its image, then identify a point stabilizer.

1. **Act on six cosets.** **(a)** Let $H$ have index six in $A_6$. The transitive coset action (@cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action) gives a nontrivial homomorphism $A_6\to S_6$, injective by simplicity (@cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating).

2. **Determine the image.** Its composite with sign is trivial, since a nontrivial map from $A_6$ into $C_2$ would have to be injective. Thus the image lies in $A_6$, and equal orders force equality.

3. **Identify the stabilizer.** The stabilizer of the point $H$ maps onto an entire point stabilizer in this alternating group, precisely the even permutations on the other five letters. Therefore $H\cong A_5$. See @[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map and @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series.

4. **Use the six Sylow subgroups.** **(b)** For simple $|G|=60$, @[the Sylow counts give]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow $n_5=6$: it is $1$ mod five, divides twelve, and cannot be one by @[the Sylow uniqueness criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Conjugation on these six subgroups is transitive and faithful by @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy and simplicity. The same sign argument embeds $G$ in $A_6$. Its index is $(6!/2)/60=6$, so (a) identifies it with $A_5$.
