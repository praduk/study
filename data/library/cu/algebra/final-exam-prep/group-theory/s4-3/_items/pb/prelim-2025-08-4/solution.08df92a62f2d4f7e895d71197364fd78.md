**Strategy.** Separate a cyclic subspace on which the cyclotomic relation holds from the rational fixed line. Compute both blocks in a basis adapted to that decomposition.

1. **Find the cyclotomic subspace.** Fix $A$ of order $p$. Choose $v=(A-I)u\ne0$. With $\Phi_p(t)=1+\cdots+t^{p-1}$, $(A^p-I)u=0$ gives $\Phi_p(A)v=0$. The @[cyclotomic cyclic-basis theorem]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclotomic-cyclic-basis provides an $A$-invariant subspace $W$ of dimension $p-1$ with basis $v,Av,\ldots,A^{p-2}v$. In that basis $A$ shifts each vector to the next and sends the last to the negative of their sum.

2. **Analyze the quotient action.** The induced action on the one-dimensional rational space $\Q^p/W$ is multiplication by a rational scalar $r$ satisfying $r^p=1$. For odd $p$ the only real solution is $1$. Choose $y\notin W$; then $(A-I)y\in W$.

3. **Lift a fixed vector.** On $W$, $A-I$ is injective: if $Aw=w$, then $0=\Phi_p(A)w=pw$, so $w=0$. An injective linear map on a finite-dimensional space to itself is onto (its images of a basis are an independent family of full size). Choose $w\in W$ with $(A-I)w=(A-I)y$. The vector $y-w$ outside $W$ is fixed.

4. **Identify the common matrix.** Appending it to the basis of $W$ gives the same explicit matrix for every such $A$: the fixed cyclic block just described and a $1$-by-$1$ identity block. A change between these rational bases gives @[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy in the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups.
