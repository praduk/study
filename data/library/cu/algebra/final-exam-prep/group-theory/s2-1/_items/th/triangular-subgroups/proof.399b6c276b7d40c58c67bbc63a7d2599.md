For @[upper triangular]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes $A,B$, a potentially nonzero term $a_{ik}b_{kj}$ of $(AB)_{ij}$ requires $i\le k\le j$. Thus $AB$ is upper triangular and $(AB)_{ii}=a_{ii}b_{ii}$. This also preserves a diagonal consisting of ones.

For an invertible upper triangular $A$, solve $Ax=e_j$ from the last row upwards. For $i>j$, the right side is zero and earlier back-substitution steps have given $x_k=0$ for $k>i$, so $x_i=0$. In row $j$ this leaves $x_j=a_{jj}^{-1}$. Hence $A^{-1}$ is upper triangular with inverse diagonal entries.

The identity is in both sets, so closure under products and inverses proves the claim by @[the subgroup definition]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup. For lower triangular @[matrices]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-notation either reverse the row and column order simultaneously or transpose the upper triangular calculations and reverse the product order.
