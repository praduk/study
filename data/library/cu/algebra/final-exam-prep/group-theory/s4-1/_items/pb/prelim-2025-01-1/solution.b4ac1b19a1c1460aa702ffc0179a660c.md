### (a) Choose the two columns

Write $V=\F_3^2$. The columns of an invertible matrix form an @[ordered basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:ordered-bases of $V$. The first column can be any of the eight nonzero vectors. Its span contains three vectors, so there are $9-3=6$ choices for the second column outside that span. Hence $|G|=8\cdot6=48$.

### (b) Use the determinant to distinguish two cosets

The @[product rule]cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-product makes $\det:G\to\F_3^\times$ a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms. The target has two elements, $1$ and $-1$, and both occur, for example on $I$ and $\operatorname{diag}(-1,1)$. The matrices of @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace one form its kernel $H$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso now gives $G/H\cong\F_3^\times$, so $H$ is a @[subgroup of index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index two.

### (c) Associate a line to each matrix of order three

Suppose $A$ has order three, and put $N=A-I$. Expanding in characteristic three gives $N^3=A^3-I=0$, whereas $N\ne0$ since $A\ne I$. We claim $N^2=0$. Otherwise choose $v$ with $N^2v\ne0$. In a relation $av+bNv+cN^2v=0$, applying $N^2$ first gives $a=0$, then applying $N$ gives $b=0$, and the original relation gives $c=0$. This would give three independent vectors in a two-dimensional space.

Thus $N^2=0$, so $\im N\subseteq\ker N$. The image is nonzero and the kernel is proper. In dimension two these spaces must be the same line $L$.

### Count the maps for each line

Fix $L$, choose $0\ne\ell\in L$, and choose $w$ outside $L$ to complete a basis. A @[linear map]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map with this kernel and image must send $\ell$ to $0$ and $w$ to either $\ell$ or $-\ell$, the two nonzero vectors of $L$. For either choice, a vector $a\ell+bw$ maps to $bN(w)$, which is zero exactly for $b=0$. Thus the kernel and image are both $L$, and $N^2=0$ since $N$ kills $L$. The two choices give different maps because they differ at $w$. Conversely, $A=I+N$ then satisfies $A^3=I+N^3=I$ and $A\ne I$, so its order is exactly three.

There are @[four lines]cu:algebra:final-exam-prep:group-theory:s1-4:th:line-count in $V$, since the eight nonzero vectors occur in pairs $\{\ell,-\ell\}$. Each $N$ determines its own line by its image, so there is no double counting. The number of order-three matrices is $\boxed{4\cdot2=8}$.
