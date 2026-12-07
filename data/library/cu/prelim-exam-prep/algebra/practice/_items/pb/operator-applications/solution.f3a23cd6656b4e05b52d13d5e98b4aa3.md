### 1. Factor each Jordan block

Over an algebraically closed field, every characteristic polynomial splits, so @[Jordan form]cu:prelim-exam-prep:algebra:linear-algebra:th:jordan-kernels gives a basis in which $A$ is a direct sum of blocks $J=\lambda I+N$. Here $N$ has ones just above the diagonal and zeros elsewhere, so a power of it is zero: each multiplication by $N$ shifts a basis vector one step toward the beginning of its block. Since $A$ is invertible its eigenvalues are nonzero. On this block put

$$
S=\lambda I,\qquad U=I+\lambda^{-1}N.
$$

Their product is $J$, and they commute because $S$ is scalar. Furthermore $U-I$ is nilpotent, which means $U$ is @[unipotent]cu:prelim-exam-prep:algebra:linear-algebra:df:canonical-data.

Taking these factors on all blocks gives commuting block diagonal matrices whose product is the Jordan form. The first factor is diagonal. The second is unipotent, since a power at least as large as every block kills all the blocks of $U-I$. If $P$ is the basis-change matrix, conjugating both factors by $P$ gives commuting factors of $A$, since $(PSP^{-1})(PUP^{-1})=PSUP^{-1}$. The first is then diagonalizable and the second still unipotent since $(PUP^{-1}-I)^m=P(U-I)^mP^{-1}$.

### 1. Apply the square condition and check the characteristic

If $A^2=I$ and $2\ne0$, consider the blocks used to construct the factors above. Each $J=\lambda I+N$ has $J^2=I$, whose diagonal gives $\lambda^2=1$. Upon subtracting the scalar term, this leaves $2\lambda N+N^2=0$. In a block of size at least two the entry immediately above the diagonal of $N$ is $1$ and the corresponding entry of $N^2$ is $0$. That equation would give $2\lambda=0$, impossible since $\lambda\ne0$. Every block thus has size one, the unipotent factor is the identity, and $A$ is diagonalizable. Equivalently, over any field of characteristic different from two, $v=(v+Av)/2+(v-Av)/2$ splits every vector into a $+1$ eigencomponent and a $-1$ eigencomponent. These eigenspaces meet only at zero because $w=-w$ implies $2w=0$. This is the @[coprime-factor decomposition]cu:prelim-exam-prep:algebra:linear-algebra:th:coprime-primary for $(t-1)(t+1)$ written explicitly.

In characteristic two take $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Its square has off-diagonal entry $2=0$ and equals $I$. Its only eigenvalue is $1$, and $(A-I)(x,y)=(y,0)$ shows the eigenspace is the line $y=0$. A two-dimensional space cannot have a basis in one line, so this $A$ is not diagonalizable.

### 2. Read the exponential in a triangular basis

Over $\C$, @[Jordan form]cu:prelim-exam-prep:algebra:linear-algebra:th:jordan-kernels gives $A=PTP^{-1}$ with $T$ upper triangular. For each $j$ the inner factors $P^{-1}P$ cancel to give $A^j=PT^jP^{-1}$. We can sum these identities in the exponential series: in the maximum row-sum norm, $\|A^j/j!\|\le\|A\|^j/j!$, and the scalar bounds sum to $e^{\|A\|}$. The series for $T$ converges by the same argument. Passing to limits of finite sums entry by entry therefore gives $\exp A=P(\exp T)P^{-1}$.

Let the diagonal entries of $T$ be $\lambda_1,\ldots,\lambda_n$. A product of upper triangular matrices is upper triangular, with diagonal entries the products of the corresponding diagonal entries: in the $(i,i)$ entry only the term with intermediate index $i$ can be nonzero. Inductively the diagonal of $T^j$ has entries $\lambda_i^j$. Thus $\exp T$ is upper triangular with diagonal entries $\sum_{j\ge0}\lambda_i^j/j!=e^{\lambda_i}$. The @[triangular determinant formula]cu:algebra:final-exam-prep:group-theory:s1-4:th:triangular-determinant and @[similarity invariance of trace and determinant]cu:algebra:final-exam-prep:group-theory:s1-4:th:invariants-and-annihilators now give

$$
\det(\exp A)=\det(\exp T)=\prod_i e^{\lambda_i}
=e^{\sum_i\lambda_i}=e^{\operatorname{tr} A}.
$$

### 3. Construct independent matrices in the kernel

The kernel of $X\mapsto AX-XA$ consists of the linear maps commuting with $A$. By @[rational canonical form]cu:prelim-exam-prep:algebra:linear-algebra:th:smith-rational, the underlying vector space splits into $A$-invariant summands $V_i$, one for each companion block. If $\dim V_i=r_i$, it has a @[cyclic generator]cu:prelim-exam-prep:algebra:linear-algebra:df:canonical-data $v_i$ for which $v_i,Av_i,\ldots,A^{r_i-1}v_i$ form a basis of $V_i$.

For each $i$ and $0\le j<r_i$, define $X_{ij}$ to act as $A^j$ on $V_i$ and as zero on every other summand. It commutes with $A$: on $V_i$ both compositions are $A^{j+1}$, and on any other summand both are zero since $A$ stays within that summand. Thus every $X_{ij}$ lies in the kernel.

Finally, suppose a linear combination $\sum_{i,j}c_{ij}X_{ij}$ is the zero map. Apply it to $v_i$ for one fixed $i$. All terms from other summands vanish, leaving $\sum_{j=0}^{r_i-1}c_{ij}A^jv_i=0$. These vectors are the basis of $V_i$, so each coefficient is zero. Repeating for each $i$ proves independence. The number of constructed maps is $\sum_i r_i=n$, the dimension of the whole direct sum. Hence the nullity is at least $\boxed{n}$ over every field.
