**Strategy.** Generate a two-sided ideal with a nonzero central element and show its inverse is central.

**Check the identity convention.** The conclusion requires the usual simple-ring convention $1\ne0$. If the zero ring is admitted, it satisfies the literal ideal condition and its center is not a field.

The @[center]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-terminology contains $0,1$ and is closed under sums, additive inverses and products, as each of these operations preserves commutation with every element. Its multiplication is commutative. For $0\ne z\in Z(R)$, centrality gives $Rz=zR$, a nonzero @[two-sided ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal. By hypothesis $Rz=R$, so $uz=1$ for some $u\in R$; centrality gives $zu=1$ also. For every $r\in R$, $ru=u(zr)u=u(rz)u=ur$, so $u\in Z(R)$. Every nonzero element of the center has a @[multiplicative inverse]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit there.

**Definitions and results used** · @[Simple ring]cu:algebra:final-exam-prep:ring-theory:s7-4:df:simple-ring · @[Field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field
