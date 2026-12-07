### 1. Involutions of determinant one in characteristic different from two

An involution has $A^2=I$ and $A\ne I$. When $2$ is invertible, every vector $v$ admits the decomposition

$$
v=\frac{v+Av}{2}+\frac{v-Av}{2}.
$$

Applying $A$ to the first summand fixes it, while applying $A$ to the second negates it, because $A^2v=v$. These two eigenspaces meet only in zero: if $Aw=w=-Aw$ then $2w=0$. Choosing bases of the two eigenspaces therefore diagonalizes $A$, with diagonal entries $1$ or $-1$.

The identity has been excluded, so at least one entry is $-1$. Since $A$ lies in the @[special linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups, the product of its two entries must be $1$. Thus both are $-1$. A scalar matrix stays the same in every basis, so $A=-I$ is the only such element.

### 1. The characteristic-two case

Now $N=A-I$ is nonzero and $N^2=A^2-2A+I=0$. Choose $v$ with $Nv\ne0$. The vectors $Nv,v$ are independent: applying $N$ to $aNv+bv=0$ gives $bNv=0$, so $b=0$, then $a=0$. They form a basis in dimension two. In that basis $A(Nv)=Nv$ and $Av=v+Nv$, so the columns of $A$ give

$$
J=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

Thus all involutions are @[conjugate]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy to $J$, since choosing a new basis conjugates a matrix. The determinant-one matrices $J$ and its transpose are distinct and both square to $I$ in characteristic two. Hence in every characteristic there is one conjugacy class, but there is precisely one **element** of order two exactly in characteristic different from two.

### 2. Count the classes with split eigenvalues over $\F_5$

An invertible matrix cannot have eigenvalue zero, so each eigenvalue is one of $1,2,3,4$. For two distinct eigenvalues, nonzero eigenvectors for them are independent: a common eigenvector on the same line would force the eigenvalues equal. Such eigenvectors give a diagonal matrix. Swapping them interchanges the diagonal entries by a change of basis. Distinct unordered pairs give different characteristic polynomials, which are @[invariant under conjugacy]cu:algebra:final-exam-prep:group-theory:s1-4:th:invariants-and-annihilators. This gives $\binom42=6$ classes.

If the only eigenvalue is $\lambda$ with multiplicity two, the characteristic polynomial is $(t-\lambda)^2$. By @[Cayley–Hamilton]cu:algebra:final-exam-prep:group-theory:s1-4:th:cayley-hamilton, $N=A-\lambda I$ satisfies $N^2=0$. When $N=0$ we have the scalar matrix $\lambda I$. Otherwise, the same independent basis $Nv,v$ as in part 1 gives the matrix with columns $(\lambda,0)$ and $(1,\lambda)$. It is not conjugate to the scalar matrix because every conjugate of a scalar matrix is itself. Both types actually occur for each nonzero $\lambda$, since their determinant is $\lambda^2\ne0$. These give another $4\cdot2=8$ classes, for a total of $\boxed{14}$.

### 3. Rational matrices of odd prime order

Let $A$ have order $p$ on $\Q^p$. The equation $A^p=I$ says that $t^p-1$ annihilates $A$. Its minimal polynomial divides every annihilating polynomial by polynomial division: the remainder would otherwise be a smaller-degree annihilator. We have

$$
t^p-1=(t-1)\Phi_p(t),\qquad \Phi_p(t)=1+t+\cdots+t^{p-1}.
$$

The two factors are distinct irreducibles over $\Q$ by @[prime cyclotomic irreducibility]cu:algebra:final-exam-prep:group-theory:s4-3:th:prime-cyclotomic-irreducibility and $\Phi_p(1)=p\ne0$.

Use the @[rational canonical form theorem]cu:prelim-exam-prep:algebra:linear-algebra:th:smith-rational. The invariant factors are monic and form a divisibility chain. The last is the minimal polynomial, and their product is the degree-$p$ characteristic polynomial. Hence every invariant factor divides $t^p-1$. Some factor must contain $\Phi_p$, since otherwise the last would divide $t-1$ and $A=I$, contrary to order $p$. Across their product $\Phi_p$ can occur only once: two copies would contribute degree $2(p-1)>p$ for odd $p$. The one remaining degree has to come from $t-1$. Therefore the characteristic polynomial is precisely $(t-1)\Phi_p$, with each irreducible occurring just once.

There can now be only one invariant factor. If there were two or more, an irreducible dividing the first would also divide the second by the chain condition and would recur in their product. Hence every such matrix has the same rational canonical form $C(t^p-1)$. Any two are similar over $\Q$, which is exactly conjugacy in $\GL_p(\Q)$.
