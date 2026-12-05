**Strategy.** Separate characteristic two from the other characteristics. Use the two eigenspaces in one case and a square-zero operator in the other.

1. **Split the eigenspaces in odd characteristic or characteristic zero.** If $\operatorname{char}F\ne2$ and $A^2=I$, each vector $v$ is the sum $(v+Av)/2+(v-Av)/2$ of a $+1$ and a $-1$ eigenvector (allow zero). The @[eigenspaces]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenspace intersect trivially. Since $\det A=1$ (@[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups), either both eigenvalues are $1$ or both are $-1$. Order exactly two excludes $I$, leaving only $-I$.

2. **Choose a basis in characteristic two.** If $\operatorname{char}F=2$, write $N=A-I$. Then $N^2=0$, and order two gives $N\ne0$. In the basis $Nv,v$ for any $v$ with $Nv\ne0$, every such $A$ has the same matrix $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ by @cu:algebra:final-exam-prep:group-theory:s4-4:rk:matrix-conjugation-basis. This proves conjugacy.

3. **Test uniqueness.** This matrix and its transpose are distinct elements of determinant one and order two even over $\F_2$. Thus uniqueness holds exactly in characteristic different from two.
