### (b) An odd-order matrix with a fixed vector

We prove (b) first, since it rules out the only possible rational @[eigenvalue]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue in (a). If $A^n=I$, @[multiplicativity of the determinant]cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-product gives $(\det A)^n=1$. Since $n$ is odd, the only rational number with $n$th power $1$ is $1$. Thus $\det A=1$.

If $1$ is an eigenvalue, choose a nonzero rational eigenvector $v$ and complete it to a basis $(v,w)$. Such a rational $v$ exists because solving $(A-I)v=0$ uses only rational coefficients. In this basis the first column is $(1,0)^T$. The second diagonal entry must be $1$ too, since the @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace of this triangular matrix is $1$. Thus for some $c\in\Q$ the matrix is $I+N$ with

$$
N=\begin{pmatrix}0&c\\0&0\end{pmatrix}.
$$

Now $N^2=0$, so $(I+kN)(I+N)=I+(k+1)N$. Starting with $k=0$ gives $(I+N)^n=I+nN$ by @[induction]cu:algebra:final-exam-prep:th:induction. Since $A^n=I$, we obtain $nc=0$. Over $\Q$ this forces $c=0$, so $A=I$, as claimed.

### (a) A single rational matrix represents every nonidentity solution

Suppose $A^3=I$ and $A\ne I$. Any rational eigenvalue $\lambda$ satisfies $\lambda^3=1$ by applying $A^3$ to an eigenvector. Over $\Q$ the equation $\lambda^3=1$ gives $\lambda=1$, since the real cube function is strictly increasing. Part (b) with $n=3$ excludes this eigenvalue for $A\ne I$. Thus $A$ has no rational eigenvector, and in particular $A-I$ is invertible. We can cancel $A-I$ in

$$
(A-I)(A^2+A+I)=A^3-I=0
$$

to get $A^2=-A-I$.

Take any nonzero $v\in\Q^2$. If $v,Av$ were dependent, $Av$ would be a rational multiple of $v$, giving a rational eigenvector. Thus they form a basis. In this basis $A$ sends $v$ to $Av$ and sends $Av$ to $-v-Av$. Using these coordinates as the two columns gives

$$
\begin{pmatrix}0&-1\\1&-1\end{pmatrix}.
$$

Every $A$ in question has this same matrix in a rational basis, so all are similar over $\Q$ by @[change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis.
