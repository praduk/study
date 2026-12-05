**Strategy.** Settle the eigenvalue obstruction first. Once a rational eigenline has been ruled out, a vector and its image form a basis in which the cubic relation determines the matrix.

1. **Determine the determinant.** **(b)** Prove this obstruction first. Since $(\det A)^n=1$ in $\Q$ with $n$ odd, $\det A=1$.

2. **Examine a rational eigenline.** If $1$ is an eigenvalue, extend a corresponding @[rational eigenvector]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue to a basis. In that basis $A=\begin{pmatrix}1&c\\0&1\end{pmatrix}$ because the determinant fixes its other diagonal entry. Its $n$th power has upper right entry $nc$, forcing $c=0$ in characteristic zero. Thus $A=I$. See @[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups and @cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-product.

3. **Exclude rational eigenvalues.** **(a)** With $A^3=I$ and $A\ne I$, part (b) rules out eigenvalue $1$. No other rational eigenvalue can occur since any rational $\lambda$ with $\lambda^3=1$ equals $1$. Consequently $A-I$ is invertible, and $(A-I)(A^2+A+I)=0$ implies $A^2+A+I=0$.

4. **Read the matrix in a cyclic basis.** For any nonzero $v\in\Q^2$, $v,Av$ are independent since there is no rational eigenvalue. In this basis $A$ has the fixed matrix $\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$, using $A^2v=-v-Av$. All such matrices are therefore conjugate over $\Q$ by change of basis (@[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal).
