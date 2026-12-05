**Strategy.** Add an indeterminate multiple of the shift matrix, establish independence before specializing, and compare the two ranks.

The kernel is precisely the @[centralizer]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer of $A$ in the @[matrix ring]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-ring. The powers of $A$ commute with $A$, but $I,A,\ldots,A^{n-1}$ can be dependent.

**Perturb by a shift.** Let $e_1,\ldots,e_n$ be the standard basis. Define $Ne_j=e_{j+1}$ for $j<n$ and $Ne_n=0$. Over $K(t)$ put $B=A+tN$. For $0\le j<n$, the polynomial vector $B^je_1$ has leading coefficient $N^je_1=e_{j+1}$ at degree $j$. This follows by choosing $tN$ in every factor to produce the degree-$j$ term. In the determinant with columns $e_1,Be_1,\ldots,B^{n-1}e_1$, the coefficient in degree $0+1+\cdots+(n-1)$ is therefore $\det(e_1,\ldots,e_n)=1$ by @[multilinearity of the determinant]cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-columns. The columns are independent over $K(t)$.

Applying a supposed relation among $I,B,\ldots,B^{n-1}$ to $e_1$ shows the matrices themselves are independent.

**Bound the rank and specialize.** All $n$ powers commute with $B$, so $X\mapsto BX-XB$ on $M_n(K(t))$ has nullity at least $n$. The @[matrix units]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit form a basis of size $n^2$. By @[rank–nullity]cu:algebra:final-exam-prep:group-theory:s1-4:th:dimension-and-rank the rank is at most $n^2-n$. In this basis the entries of the commutator map are polynomial in $t$, and at $t=0$ it becomes $\varphi$. The @[specialization bound for ranks]cu:algebra:final-exam-prep:ring-theory:s7-5:rk:specializing-matrix-rank gives the same rank bound for $\varphi$ over $K$. Subtracting from $n^2$ proves the claim.

For $n=1$ this also says every scalar commutes with $A$.
