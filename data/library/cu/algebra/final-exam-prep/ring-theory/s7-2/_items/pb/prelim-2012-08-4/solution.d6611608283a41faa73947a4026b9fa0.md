**Strategy.** Pass to an eigenbasis and compare the entries of the two matrix products.

**Choose an eigenbasis.** Write the $n$ distinct eigenvalues as $\lambda_1,\ldots,\lambda_n$ and choose corresponding nonzero eigenvectors $v_i$. They are independent: in a shortest nonzero dependence among different eigenvectors, apply $B-\lambda_j I$ for one of the terms. It kills that term and scales each other by a nonzero scalar, contradicting minimality.

There are $n$ independent vectors in dimension $n$, so by @[the basis extension theorem]cu:algebra:final-exam-prep:group-theory:s1-4:th:basis-extension the $v_i$ form a basis and $B$ becomes $\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$ (@[diagonalization in an eigenbasis]cu:algebra:final-exam-prep:group-theory:s1-4:th:eigenbasis-diagonal).

**Identify the commuting matrices.** In these coordinates $AB=BA$ means $a_{ij}\lambda_j=\lambda_i a_{ij}$ for every $i,j$. Off the diagonal $\lambda_j-\lambda_i\ne0$, forcing $a_{ij}=0$; on the diagonal the equality is automatic. The entire centralizer is therefore the diagonal matrix ring in this basis (@[Matrix ring]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-ring). It is closed under sums and scalar multiples and has basis the $n$ matrices $E_{ii}$ with a single diagonal one. Conjugating back preserves sums and scalar multiples, proving the dimension statement in the original coordinates.

**Definitions and results used** · @[Matrix unit]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit · @[Centralizer in a ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-centralizer
