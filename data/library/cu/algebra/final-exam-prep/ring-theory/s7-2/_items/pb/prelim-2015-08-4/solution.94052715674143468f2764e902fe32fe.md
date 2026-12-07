### Find a candidate polynomial from one vector

The @[one-invariant-factor criterion]cu:algebra:final-exam-prep:ring-theory:s7-2:rk:cyclic-matrix-basis gives a @[cyclic vector]cu:algebra:final-exam-prep:ring-theory:s7-2:df:cyclic-vector $v$. This means that $v,Av,\ldots,A^{n-1}v$ form a @[basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis for $K^n$. To see where $v$ comes from, take the basis in which $A$ has one companion block. In that basis $A$ sends the first basis vector to the second, the second to the third, and so on through the last. Taking $v$ to be the first basis vector therefore produces the whole basis by successive powers of $A$. If we can predict $B$ on these vectors, then we know $B$ everywhere.

First expand $Bv$ in this basis. There are unique coefficients $c_j\in K$ such that

$$
Bv=c_0v+c_1Av+\cdots+c_{n-1}A^{n-1}v.
$$

Take $p(x)=c_0+c_1x+\cdots+c_{n-1}x^{n-1}$. The expansion says precisely that $Bv=p(A)v$. Agreement on this single vector is the starting point.

### Extend the agreement to the entire cyclic basis

Because $BA=AB$, we may move $B$ past each of the $j$ copies of $A$ in $A^j$. Thus for $0\le j<n$,

$$
B(A^jv)=A^jBv=A^jp(A)v=p(A)(A^jv).
$$

The last equality holds because $A^j$ commutes with every power of $A$ appearing in $p(A)$. Now $B$ and $p(A)$ agree on **every** vector in the basis. By @[linearity]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map they agree on every linear combination, so $\boxed{B=p(A)}$.
