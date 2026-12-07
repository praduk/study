### (a) An explicit isomorphism for the conjugation action

In the @[semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect where the second factor @[acts by conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation, multiplication is

$$
(a,b)(c,d)=(abcb^{-1},bd).
$$

Notice what happens if we multiply the two coordinates of this answer: $(abcb^{-1})(bd)=abcd=(ab)(cd)$. This suggests the map

$$
T:G\rtimes G\longrightarrow G\times G,\qquad T(a,b)=(ab,b).
$$

Indeed, $T((a,b)(c,d))=(abcd,bd)$. In the @[direct product]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product, $T(a,b)T(c,d)=(ab,b)(cd,d)=(abcd,bd)$ as well. Thus $T$ preserves multiplication. Given $(x,y)$ in the target, the second coordinate forces $b=y$ and the first then forces $a=xy^{-1}$. This provides the inverse map and proves the @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism for every group $G$.

### (b) A different action can produce a nonabelian group

Let $G=C_2\times C_2$, written as pairs of residues modulo two. Write $\tau(u,v)=(v,u)$ for the coordinate swap on the first copy. Let $(i,j)$ in the second copy act by $\tau^i$. This is a well-defined @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms to $\Aut(G)$: $\tau^2$ is the identity and addition of first coordinates corresponds to composition of the swaps. It therefore specifies a semidirect product.

Conjugation by the acting element $(1,0)$ sends the normal-factor element $(1,0)$ to $(0,1)$, a different element. Hence these two elements of the semidirect product do not commute. On the other hand the direct product $G\times G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group because each coordinate group is abelian. Since an isomorphism preserves commutativity, the two products cannot be isomorphic.
