**Strategy.** The identity $M^2=I$ pairs each vector $v$ with $Mv$. Their sum and difference are natural eigenvector candidates by @[the eigenvector definition]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue. Whether $2$ is invertible controls the decomposition.

1. **Build both eigenspaces.** If $\operatorname{char}k\ne2$, write

   $$
   v=\frac{v+Mv}{2}+\frac{v-Mv}{2}.
   $$

   Applying $M$ to the first summand fixes it, and applying $M$ to the second negates it. Thus the eigenspaces for $1$ and $-1$ span, allowing one to be zero.
2. **Check independence.** A vector in both spaces satisfies $w=-w$, hence $2w=0$ and $w=0$. By @[the zero-intersection test]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-intersection the sum is direct. By @[the direct sum basis theorem]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-basis, combining bases gives an eigenbasis. This proves @[diagonalizability]cu:algebra:final-exam-prep:group-theory:s1-4:df:diagonalizable over $k$. By @[the definition of characteristic]cu:algebra:final-exam-prep:group-theory:s1-4:df:field-characteristic, $2$ is a nonzero scalar and hence invertible in this case.
3. **Test characteristic two.** Over such a field take $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Multiplication gives $M^2=I$ because $1+1=0$. Its characteristic polynomial is $(t-1)^2$ by @[characteristic polynomial]cu:algebra:final-exam-prep:group-theory:s1-4:df:characteristic-polynomial and @[the triangular determinant formula]cu:algebra:final-exam-prep:group-theory:s1-4:th:triangular-determinant. A diagonal matrix with that characteristic polynomial must be $I$. If $M$ were diagonalizable, @[the eigenbasis criterion]cu:algebra:final-exam-prep:group-theory:s1-4:th:eigenbasis-diagonal would give $M=SIS^{-1}=I$, contradicting its upper-right entry.
