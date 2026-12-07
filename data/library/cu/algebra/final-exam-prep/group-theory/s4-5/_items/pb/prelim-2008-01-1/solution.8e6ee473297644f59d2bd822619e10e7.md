### Conjugation moves the Sylow subgroups

Let $P$ be a Sylow $p$-subgroup. It contains a nonidentity element because $p\mid |G|$. It is also proper. Indeed, if $G=P$, the @[center theorem for finite p-groups]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p gives $Z(G)\ne1$. The @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center is normal, so simplicity forces $Z(G)=G$, which would make $G$ @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group.

A @[simple group]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series has no proper nontrivial @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality. Thus $P$ is not normal, and its conjugates include another @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language. In particular $n>1$.

### The permutation action embeds $G$ in $S_n$

Number the Sylow subgroups $P_1,\ldots,P_n$. Conjugating them gives an @[action homomorphism]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation $\varphi:G\to S_n$, where $\varphi(g)(i)=j$ when $gP_i g^{-1}=P_j$. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, some element takes $P_1$ to $P_2$. That element is outside the kernel, since it induces a permutation moving the letter $1$. Hence the kernel is proper. As a normal subgroup of the simple group $G$, it must be trivial.

By the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, $\varphi$ identifies $G$ with its image in $S_n$. Applying @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange to that subgroup gives $|G|=|\varphi(G)|\mid |S_n|=n!$.
