### If $G$ is nonabelian, use conjugation

There exist $a,b\in G$ with $ab\ne ba$. Define $c_a(x)=axa^{-1}$. This preserves products because $a(xy)a^{-1}=(axa^{-1})(aya^{-1})$, and it has inverse $c_{a^{-1}}$. Thus it is an @[automorphism]cu:algebra:final-exam-prep:group-theory:s4-4:df:automorphisms. Since $ab\ne ba$, we have $c_a(b)\ne b$, so this automorphism differs from the identity.

### If $G$ is abelian, first try inversion

Define $\iota(x)=x^{-1}$. Commutativity gives $(xy)^{-1}=y^{-1}x^{-1}=x^{-1}y^{-1}$, and applying inversion twice returns $x$. Hence $\iota$ is an automorphism. It works unless $x=x^{-1}$ for every $x$, equivalently $x^2=1$ for every $x$.

### When inversion fixes everything, swap two basis elements

In this last case use additive notation. The relation $x+x=0$ makes $G$ a @[vector space over the two-element field]cu:algebra:final-exam-prep:group-theory:s4-4:df:elementary-abelian with scalar multiplication given by $0x=0$ and $1x=x$, and the scalar sum $1+1=0$ is consistent exactly because $x+x=0$. Since $|G|>2$, choose distinct nonzero vectors $u,v$. Over $\F_2$, any combination with at least one nonzero coefficient is $u$, $v$, or $u+v$. None vanishes, since $u+v=0$ would imply $u=v$. Thus $u,v$ are independent.

@[Extend the pair to a basis]cu:algebra:final-exam-prep:group-theory:s4-4:rk:two-element-basis. For infinite $G$, assume the usual @[axiom of choice]cu:algebra:final-exam-prep:df:choice-and-well-ordering. By @[Zorn’s lemma]cu:algebra:final-exam-prep:th:zorn there is a maximal independent set containing the pair, since any finite relation in a union of a chain would already occur in one member. Such a set spans. Otherwise choose $w$ outside its span and adjoin it. Any relation with nonzero coefficient on $w$ would express $w$ in the old span, and a relation with zero coefficient on $w$ would already contradict independence of the old set. Thus the larger set would still be independent, contradicting maximality.

Swap $u$ and $v$, fixing all other basis elements, and extend linearly using unique basis expansions. This map preserves addition and is its own inverse, so it is an automorphism of $G$. It moves $u$, giving the required nonidentity automorphism also in the last case.
