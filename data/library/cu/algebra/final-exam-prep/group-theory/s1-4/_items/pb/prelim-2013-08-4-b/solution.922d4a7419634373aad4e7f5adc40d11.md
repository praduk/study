### An eigenbasis when the characteristic is different from two

We need a basis of vectors that $M$ sends to scalar multiples of themselves. Applying $M$ twice returns every vector to its starting point. In particular, $M$ interchanges $v$ and $Mv$, so it fixes their sum and negates their difference. Since $2$ is invertible in this characteristic, set

$$
v_+=\frac{v+Mv}{2},\qquad v_-=\frac{v-Mv}{2}.
$$

Then $v=v_++v_-$. Substitution of $M^2v=v$ gives $Mv_+=v_+$ and $Mv_-=-v_-$. Thus every vector is a sum of vectors in the two @[eigenspaces]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenspace $E_1$ and $E_{-1}$.

A vector $w$ lying in both satisfies $w=Mw=-w$, so $2w=0$ and $w=0$. The two spaces therefore form a @[direct sum]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-intersection. Taking a basis of each and joining them gives a @[basis of the whole space]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-basis. In this basis $M$ is diagonal, with each diagonal entry equal to $1$ or $-1$.

### A counterexample in characteristic two

Over an algebraically closed field of characteristic two, take

$$
M=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

Squaring it gives diagonal entries $1$ and upper-right entry $1+1=0$, so $M^2=I$. If $Mv=\lambda v$ for $v\ne0$, then $v=M^2v=\lambda^2v$, so $\lambda^2=1$. In characteristic two this means $(\lambda-1)^2=0$, hence $\lambda=1$. A diagonal form could therefore only be $I$. But the identity in one basis is the identity in every basis, and $M\ne I$. Hence $M$ is not @[diagonalizable]cu:algebra:final-exam-prep:group-theory:s1-4:df:diagonalizable.
