For $A\in M_n(F)$ write $\operatorname{tr}A=\sum_i A_{ii}$ and $\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)\prod_i A_{i,\sigma(i)}$. Here the sign is $(-1)$ to the number of inversions. Expanding by columns gives the unique alternating multilinear function taking value 1 on the standard ordered basis: expansion in basis columns kills repeated indices and gives the indicated signed sum.

For an endomorphism $T$ with matrix $A$, put $\chi_T(t)=\det(tI-A)$. The value of $f(t)=\sum a_jt^j$ at $T$ is $\sum a_jT^j$, with constant term acting as $a_0I$. An annihilating polynomial satisfies $f(T)=0$; the minimal polynomial $m_T$ is the monic one of least degree. For the zero-dimensional space set $m_T=\chi_T=1$.

A scalar $\lambda\in F$ is an eigenvalue when $Tv=\lambda v$ for some $v\ne0$. Its eigenspace is $\ker(T-\lambda I)$. Its algebraic multiplicity is its multiplicity as a root of $\chi_T$; its geometric multiplicity is the dimension of that kernel. An invariant subspace $W$ satisfies $T(W)\subseteq W$. The induced map on $V/W$ sends $v+W$ to $Tv+W$. Diagonalizability over $F$ means that $V$ has a basis of eigenvectors over this particular field.

Dummit and Foote, §§11.4, 12.2, pp. 435–440, 472–478.
