For $A=(a_{ij})\in M_n(F)$ over @[a field]cu:algebra:final-exam-prep:group-theory:s1-4:df:field $F$, or more generally over a @[commutative ring with identity]cu:algebra:final-exam-prep:group-theory:s1-4:df:scalar-rings, its **determinant** is the scalar

$$
\det A=\sum_{\sigma\in S_n}(-1)^{I(\sigma)}\prod_{i=1}^n a_{i,\sigma(i)},
$$

where $I(\sigma)$ counts pairs $i<j$ with $\sigma(i)>\sigma(j)$. The determinant of the empty @[square matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-notation is $1$. The **permutation matrix** of $\tau\in S_n$ has a $1$ in position $(\tau(j),j)$ for each $j$ and zeros elsewhere. In the determinant sum, only $\sigma=\tau^{-1}$ can contribute. Thus this determinant is the sign of $\tau$, interpreted in the coefficient ring, since the sign of its inverse equals its sign.
