### (a) The stabilizer of the identity coset

Under left multiplication, $g$ fixes the point $H=1H$ exactly when $gH=H$. If $gH=H$, then $g=g\cdot1$ lies in $H$. Conversely, if $g\in H$, left multiplication by $g$ permutes the elements of $H$, so $gH=H$. Thus the @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer $\Stab_G(H)$ is $H$ itself.

### (b) Bound the number of homomorphisms

Choose a finite @[generating set]cu:algebra:final-exam-prep:group-theory:s2-4:df:generation $g_1,\ldots,g_d$ for $G$. Every element of $G$ is a word in these generators and their inverses, so a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms is @[determined by their images]cu:algebra:final-exam-prep:group-theory:s1-6:th:homomorphism-generators. Each image has $n!$ possible values in $S_n$. There are therefore at most $(n!)^d$ homomorphisms $G\to S_n$. Relations among the generators may rule out some assignments, which only decreases this finite bound.

### (c) Recover an index-$n$ subgroup from an action

Fix the subgroup $P=\Stab_{S_n}(1)=\{\sigma\in S_n:\sigma(1)=1\}$. For any $H\le G$ @[of index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index $n$, label its cosets by $1,\ldots,n$, giving $H$ the label $1$. The @[coset action]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action gives a homomorphism $\rho_H:G\to S_n$. Part (a) now says precisely

$$
g\in H\iff\rho_H(g)(1)=1\iff\rho_H(g)\in P.
$$

Hence $H=\rho_H^{-1}(P)$. Every subgroup of index $n$ occurs as the @[inverse image]cu:algebra:final-exam-prep:df:maps-and-images of this *same* $P$ under some homomorphism from (b). Different ways to label the cosets may give several homomorphisms for the same $H$. Nevertheless each homomorphism has just one inverse image of $P$. Thus the number of index-$n$ subgroups is at most the number of homomorphisms, which is at most $(n!)^d$ even for infinite $G$.
