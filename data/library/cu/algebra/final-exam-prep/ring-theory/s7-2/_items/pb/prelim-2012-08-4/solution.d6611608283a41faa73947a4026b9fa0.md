### Use the eigenspaces to see what a commuting matrix can do

Let $v_1,\ldots,v_n$ be @[eigenvectors]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue for the $n$ distinct eigenvalues $\lambda_1,\ldots,\lambda_n$. Eigenvectors for distinct eigenvalues are independent. Indeed, in a shortest nontrivial relation among them, applying $B-\lambda_i I$ kills one term and rescales every other term by a nonzero scalar. This would give a shorter relation, and a one-term relation on a nonzero vector is impossible. Thus these $n$ vectors form an @[eigenbasis]cu:algebra:final-exam-prep:group-theory:s1-4:th:eigenbasis-diagonal. In that @[basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis the $\lambda_i$-eigenspace is exactly the line $Kv_i$, since the coefficient of $v_j$ in an eigenvector for $\lambda_i$ must satisfy $(\lambda_j-\lambda_i)c_j=0$. Indeed, writing $w=\sum_j c_jv_j$, the equation $Bw=\lambda_iw$ becomes

$$
\sum_j c_j\lambda_j v_j=\sum_j c_j\lambda_i v_j.
$$

Uniqueness of basis coefficients gives the coefficient condition above. For $j\ne i$ the scalar $\lambda_j-\lambda_i$ is invertible, so $c_j=0$.

If $AB=BA$, then

$$
B(Av_i)=A(Bv_i)=A(\lambda_i v_i)=\lambda_i Av_i.
$$

Consequently $Av_i$ lies in $Kv_i$, including the possibility $Av_i=0$. Thus $A$ must send $v_i$ to $c_i v_i$ for some $c_i\in K$.

### Count the free coefficients

Conversely, choose any $c_1,\ldots,c_n$. Prescribing $Av_i=c_i v_i$ on a basis defines a unique @[linear map]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map. Both $AB$ and $BA$ send each $v_i$ to $\lambda_i c_i v_i$, so they agree everywhere. We have now described exactly the @[centralizer of a matrix]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer.

In the chosen basis these are precisely the diagonal matrices. They contain the zero matrix and are closed under sums and @[scalar multiples]cu:algebra:final-exam-prep:group-theory:s1-4:df:maps-and-coordinates. The $n$ @[matrix units]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit $E_{11},\ldots,E_{nn}$ form a basis: the coefficient of $E_{ii}$ is exactly $c_i$. Hence the required vector space has @[dimension]cu:algebra:final-exam-prep:group-theory:s1-4:df:vector-dimension $\boxed{n}$.
