**Strategy.** Determine a commuting matrix from its value on one cyclic vector.

**Recover a polynomial from one vector.** The one-invariant-factor hypothesis gives a cyclic vector $v$ whose vectors $v,Av,\ldots,A^{n-1}v$ form a basis (@cu:algebra:final-exam-prep:ring-theory:s7-2:rk:cyclic-matrix-basis). Expand the single vector $Bv$ in this basis: $Bv=\sum_{j=0}^{n-1}c_jA^jv=p(A)v$, where $p(x)=\sum_{j=0}^{n-1}c_jx^j$. This produces the candidate polynomial, of degree below $n$ unless zero.

**Verify equality on every basis vector.** Now $BA=AB$ implies $BA^i=A^iB$ by induction, while a polynomial in $A$ commutes with every power of $A$. Hence $B(A^iv)=A^iBv=A^ip(A)v=p(A)(A^iv)$ for each basis vector. Equality on a basis gives $B=p(A)$. Conversely all polynomials in $A$ commute with $A$, so the centralizer ring is exactly $K[A]$. The representative of degree below $n$ is unique since its action on $v$ records its coefficients in the cyclic basis.

**Definitions and results used** · @[Cyclic vector of a matrix]cu:algebra:final-exam-prep:ring-theory:s7-2:df:cyclic-vector · @[Centralizer in a ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer
