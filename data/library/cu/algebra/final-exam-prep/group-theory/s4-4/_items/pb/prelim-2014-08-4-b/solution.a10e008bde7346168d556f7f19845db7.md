### Reduce the cubic equation to a quadratic one

If $A$ were singular, its rational kernel would contain a nonzero vector $v$. The relation $Av=0$ would then make $v$ a rational @[eigenvector]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue with eigenvalue zero, contrary to the hypothesis. Hence $A$ is invertible. Multiplying $A^3=-A$ by $A^{-1}$ gives $A^2=-I$.

### Choose a basis in which the action is explicit

Choose any nonzero $v\in\Q^2$. If $v$ and $Av$ were dependent, then $Av=cv$ for some rational $c$, again contradicting the absence of a rational eigenvector. Thus $(v,Av)$ consists of two independent rational vectors in a two-dimensional space and is a @[basis]cu:algebra:final-exam-prep:group-theory:s4-4:rk:finite-basis-tools.

The image of the first basis vector is $Av$, which has coordinates $(0,1)^T$ in this basis. The image of the second is $A^2v=-v$, which has coordinates $(-1,0)^T$ since $-v=(-1)v+0(Av)$. Placing these as columns gives

$$
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

Explicitly, if $S$ has columns $v,Av$ in the original coordinates, then $S$ is rational and invertible, and this matrix equals $S^{-1}AS$ by @[change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis. This proves similarity over $\Q$.
