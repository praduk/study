**Strategy.** Let the group act on each of its small conjugacy classes. Compute the simultaneous kernel, then use solvability of the resulting permutation images and the kernel.

1. **Identify the kernel of simultaneous conjugation.** Let $G$ act by conjugation on each class $C$. This gives a homomorphism $G\to\prod_C\Sym(C)$ with kernel $Z(G)$, since fixing every class *pointwise* is commuting with every element (@[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal, @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso).

2. **Prove the ambient permutation groups are solvable.** Each factor embeds in $S_4$ by fixing unused letters. The series $1\trianglelefteq V_4\trianglelefteq A_4\trianglelefteq S_4$ shows $S_4$ is solvable (@cu:algebra:final-exam-prep:group-theory:s3-4:df:solvability). Here $V_4$ consists of the identity and three double transpositions. Their products stay in $V_4$, conjugation relabels them (@cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes), and the successive factors are abelian of orders $4,3,2$ (@[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map, @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange).

3. **Pass to subgroups and extensions.** Finite products and subgroups of solvable groups are solvable: intersect a normal series with a subgroup; each resulting factor embeds in the original abelian factor by @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. For a product take the products of the successive terms, padding the shorter series by identities. Consequently $G/Z(G)$ is solvable, and $Z(G)$ is abelian, so @cu:algebra:final-exam-prep:group-theory:s3-4:th:solvable-extension finishes.

**Composition series for the group used in step 2.** Let $D=\langle(12)(34)\rangle$. Since $V_4$ is abelian, $D\trianglelefteq V_4$. Inserting $D$ gives

$$
1\trianglelefteq D\trianglelefteq V_4\trianglelefteq A_4\trianglelefteq S_4.
$$

From left to right the factors are $C_2,C_2,C_3,C_2$. Their orders are the successive indices, and @[a group of prime order]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group is cyclic and has no nontrivial proper subgroup. Each factor is therefore @[simple]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series, as required by the @[definition of a composition series]cu:algebra:final-exam-prep:group-theory:s3-4:df:composition-series.
