Let $K$ be a field and let $M(t)$ be a matrix with entries in $K[t]$. Its **rank** over a field is the dimension of its column span. It equals the greatest size of a nonzero minor, the determinant of a square submatrix. Indeed a nonzero $k$-minor gives $k$ independent columns.

Conversely, choose $k$ independent columns. Their $k$-column matrix has row rank $k$ by @[equality of row rank and column rank]cu:algebra:final-exam-prep:group-theory:s1-4:th:transpose-rank, so $k$ of its rows form a nonsingular square minor. Use rank zero when all entries are zero.

Compute first over the @[fraction field]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field $K(t)$. If the rank there is at most $r$, then every $(r+1)$-minor vanishes as a rational function. The map $K[t]\to K(t)$ is injective by the @[fraction construction]cu:algebra:final-exam-prep:ring-theory:s7-5:th:fractions, so those determinants are identically zero polynomials. Substituting $t=0$ makes every such minor of $M(0)$ zero as well.

Thus specializing can decrease rank but cannot increase it above the rank over $K(t)$. This argument works over finite fields too. A polynomial's being zero in $K(t)$ means all its coefficients vanish.
