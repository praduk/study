### Two distinct eigenvalues

Any matrix with @[eigenvalue]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue zero has a nonzero vector in its kernel and hence fails to be invertible. The available eigenvalues are therefore the four elements $1,2,3,4$ of $\F_5^\times$.

If $\lambda\ne\mu$ are the two eigenvalues, choose a nonzero eigenvector for each. They are independent because a nonzero multiple of a $\lambda$-eigenvector still has eigenvalue $\lambda$ and cannot have eigenvalue $\mu$. In this basis the matrix is $\operatorname{diag}(\lambda,\mu)$. Swapping the basis vectors exchanges $\lambda$ and $\mu$, so only their unordered pair matters. Different unordered pairs have different @[characteristic polynomials]cu:algebra:final-exam-prep:group-theory:s1-4:df:characteristic-polynomial, which @[similarity preserves]cu:algebra:final-exam-prep:group-theory:s1-4:th:characteristic-similarity. There are four choices of first eigenvalue and three of a different second eigenvalue. Each unordered pair is counted in both orders, so there are $4\cdot3/2=6$ classes here.

### A repeated eigenvalue

Fix a nonzero $\lambda$. One possibility is the @[scalar matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes $\lambda I$, which is unchanged by every conjugation. If $A$ is nonscalar with characteristic polynomial $(t-\lambda)^2$, then $N=A-\lambda I$ is nonzero and $N^2=0$ by @[Cayley–Hamilton]cu:algebra:final-exam-prep:group-theory:s1-4:th:cayley-hamilton. Choose $v$ with $Nv\ne0$. Since $N(Nv)=0$ while $Nv\ne0$, $v$ and $Nv$ cannot be proportional. In the basis $(Nv,v)$ we have $A(Nv)=\lambda Nv$ and $Av=Nv+\lambda v$. Thus the representative is

$$
\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}.
$$

All nonscalars for this $\lambda$ give this same matrix after @[change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis. It is distinct from the scalar class and is invertible since $\lambda\ne0$. Each of the four repeated eigenvalues therefore contributes exactly two classes. The total is $\boxed{6+4\cdot2=14}$.
