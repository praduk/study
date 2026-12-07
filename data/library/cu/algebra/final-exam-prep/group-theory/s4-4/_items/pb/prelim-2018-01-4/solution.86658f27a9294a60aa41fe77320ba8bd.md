### In characteristic different from two, only $-I$ has order two

Let $A$ have order two in $\mathrm{SL}_2(F)$. Thus $A^2=I$, $A\ne I$ and $\det A=1$. If $2\ne0$ in $F$, each vector has the decomposition

$$
v=\frac{v+Av}{2}+\frac{v-Av}{2}.
$$

Applying $A$ and using $A^2v=v$ shows that the first summand is fixed and the second is negated. The two @[eigenspaces]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenspace intersect only at zero, since $w=-w$ forces $2w=0$. Joining bases of the two spaces therefore gives an @[eigenbasis]cu:algebra:final-exam-prep:group-theory:s1-4:df:diagonalizable with diagonal entries in $\{1,-1\}$.

The two entries have product $1$, so they are both $1$ or both $-1$. A @[scalar matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes gives the same scalar operator in every basis. The first case would give $A=I$, contrary to order two, leaving $A=-I$. This matrix really has order two and @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace one because $-1\ne1$. Uniqueness implies the requested conjugacy here.

### In characteristic two, all involutions have the same matrix in a suitable basis

Put $N=A-I$. Expanding gives $N^2=A^2-2A+I=0$, and $N\ne0$ since $A\ne I$. Choose $v$ with $Nv\ne0$. To test independence, suppose $aNv+bv=0$. Applying $N$ gives $bNv=0$, hence $b=0$ and then $a=0$. This proves that $Nv,v$ are independent. In this basis $A=I+N$ fixes $Nv$ and sends $v$ to $v+Nv$, so its matrix is

$$
J=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

If $P^{-1}AP=J$ and $Q^{-1}BQ=J$, substitute the first expression for $J$ in $B=QJQ^{-1}$ to obtain $B=(QP^{-1})A(QP^{-1})^{-1}$. The matrix $QP^{-1}$ is invertible over $F$. Thus any two @[involutions]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order are conjugate by an invertible @[change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis over $F$, as required by @[matrix similarity]cu:algebra:final-exam-prep:group-theory:s4-4:rk:matrix-conjugation-basis.

$J$ and its transpose are distinct because their nonzero off-diagonal entries are in different positions. Each has determinant one, is nonidentity, and squares to $I$ because $1+1=0$. This works even over $\F_2$. Therefore the necessary and sufficient condition for a **unique** order-two element is $\boxed{\operatorname{char}F\ne2}$.
