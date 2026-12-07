### (a) Let $A_6$ permute the six cosets

Let $H\le A_6$ have index six. Label the left cosets of $H$ by six letters. Left multiplication gives a @[coset action]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action $\varphi:A_6\to S_6$. It is transitive because $yx^{-1}$ sends $xH$ to $yH$. In particular it is nontrivial. Its kernel is a proper normal subgroup, so the assumed @[simplicity of A₆]cu:algebra:final-exam-prep:group-theory:s4-6:th:alternating forces the kernel to be trivial.

The permutations of the cosets are all even. To see why, compose $\varphi$ with the @[sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map to get a map from $A_6$ to a group of order two. If the composite were nontrivial, simplicity would again force it to be injective, which is impossible because $|A_6|=6!/2=360>2$. Thus the image of $\varphi$ lies in the alternating group on the six cosets. It has $360$ members by injectivity, so it is the **entire** alternating group on those cosets.

Which elements of $A_6$ fix the particular coset $H$? The equation $gH=H$ holds exactly when $g\in H$. Hence $\varphi$ identifies $H$ with the full stabilizer of one letter in this alternating group. Restricting to the other five letters gives an isomorphism with $A_5$, since any even permutation of the five letters extends uniquely by fixing the sixth.

### (b) Produce an index-six subgroup of $A_6$ from $G$

Assume $G$ is simple of order $60$. By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, $n_5\mid12$ and $n_5\equiv1\pmod5$, giving $1$ or $6$. A count of one would give a @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal of order five. Thus there are six such subgroups. Conjugation permutes them transitively by @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, giving a nontrivial map $G\to S_6$.

Its kernel is proper and normal, hence trivial by @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series. As in (a), composing with sign must be trivial since an injection from $G$ into a group of order two is impossible. We have therefore embedded $G$ in $A_6$. Its image has order $60$ and index $360/60=6$. Part (a) now identifies that image, and therefore $G$, with $A_5$.
