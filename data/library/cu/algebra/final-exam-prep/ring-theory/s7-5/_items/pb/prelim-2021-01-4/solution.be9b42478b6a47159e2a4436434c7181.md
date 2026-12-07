### Create a matrix with $n$ independent commuting powers

The kernel consists of the matrices $X$ with $AX=XA$, the @[centralizer]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer of $A$. The first candidates are $I,A,\ldots,A^{n-1}$, since powers of $A$ commute with $A$. They need not be independent: if $A=I$, for example, they are all $I$. We will introduce a variable $t$ to get independent powers, then prove the @[dimension]cu:algebra:final-exam-prep:group-theory:s1-4:df:vector-dimension bound still holds when we set $t=0$.

On the standard @[basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis $e_1,\ldots,e_n$ define a shift $N$ by $Ne_j=e_{j+1}$ for $j<n$ and $Ne_n=0$. Work over the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field $K(t)$ of @[rational functions]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field in an @[indeterminate]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $t$, and set $B=A+tN$. The vector $B^je_1$ has polynomial entries of degree at most $j$. Its coefficient of $t^j$ comes from choosing $tN$ in **every** factor of $(A+tN)^j$. It is $N^je_1=e_{j+1}$ for $0\le j<n$.

Consider the @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace of the matrix with columns $e_1,Be_1,\ldots,B^{n-1}e_1$. No term in that determinant has degree greater than $0+1+\cdots+(n-1)$. By @[multilinearity in the columns]cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-columns, its coefficient at this degree is the determinant of the leading columns $e_1,\ldots,e_n$, which is $1$. The determinant is therefore a nonzero polynomial and is invertible in $K(t)$. Its columns are @[linearly independent]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-independence. If $\sum_{j=0}^{n-1}c_jB^j=0$ as matrices over $K(t)$, applying the relation to $e_1$ gives a relation among those columns, forcing every $c_j=0$.

### Transfer the dimension bound to the original matrix

The map $L_t:X\mapsto BX-XB$ is linear on the $n^2$-dimensional space of matrices over $K(t)$. Its kernel contains the $n$ independent powers just found. By @[rank–nullity]cu:algebra:final-exam-prep:group-theory:s1-4:th:dimension-and-rank, its @[rank]cu:algebra:final-exam-prep:group-theory:s1-4:df:rank-nullity is at most $r=n^2-n$.

Use the @[matrix units]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit as a basis for this map. Its matrix has polynomial entries in $t$ because the coefficients of $BE_{ij}-E_{ij}B$ are entries of $B$ or their differences.

For example, the entry in row $k$, column $\ell$ of $BE_{ij}$ is $B_{ki}$ when $\ell=j$ and zero otherwise. For $E_{ij}B$ it is $B_{j\ell}$ when $k=i$ and zero otherwise. These coefficient differences form the column of the matrix of $L_t$ corresponding to $E_{ij}$.

Rank at most $r$ means every $(r+1)$-rowed @[square minor]cu:algebra:final-exam-prep:group-theory:s1-4:df:cofactor-adjugate has determinant zero. Each determinant is a polynomial, and a polynomial that is zero as an element of $K(t)$ is identically zero. In particular its value at $t=0$ is zero. Hence the @[rank after specialization]cu:algebra:final-exam-prep:ring-theory:s7-5:rk:specializing-matrix-rank is still at most $r$.

Equivalently, if the specialized rank were bigger than $r$, some minor of size $r+1$ would have a nonzero value at $0$. Its determinant could never have been the zero polynomial. This is why a bound obtained over $K(t)$ gives a bound in the needed direction.

At $t=0$, $B=A$, so the resulting map is precisely $\varphi$. Applying rank–nullity over $K$ gives $\dim_K\ker\varphi=n^2-\operatorname{rank}\varphi\ge n$. Using an indeterminate makes the argument valid even for a finite field $K$.
