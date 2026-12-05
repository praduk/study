**Strategy.** Absorb an inner action into the first coordinate by a change of variables. For a contrasting example use a nontrivial coordinate swap on a Klein four-group.

1. **Find an explicit isomorphism.** **(a)** In the @[semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, $(a,b)(c,d)=(abcb^{-1},bd)$. Define $T(a,b)=(ab,b)$ into the @[direct product]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product. The image of that product is $(abcd,bd)$, which equals $(ab,b)(cd,d)$ in the direct product. The inverse function is $(x,y)\mapsto(xy^{-1},y)$, proving an isomorphism.

2. **Choose a nontrivial action.** **(b)** Use $G=C_2\times C_2$, written additively. Let the first generator of the acting copy interchange the two coordinates of the normal copy, and its second generator act trivially. This is an @[action by automorphisms]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, since the interchange has order two and commutes with the identity.

3. **Distinguish the two products.** An element $(1,0)$ of the normal copy is carried to $(0,1)$ by conjugation with the first acting generator, so these elements do not commute in $G\rtimes G$. The direct product of two abelian groups is abelian, so the groups cannot be isomorphic.
