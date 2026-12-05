In positive size $n$, let $B(t)=\operatorname{adj}(tI-A)=\sum_{j=0}^{n-1}B_jt^j$. Cofactor expansion gives $(tI-A)B(t)=\chi_A(t)I$: each diagonal entry expands the determinant and each off-diagonal entry expands one with a repeated row.

Write $\chi_A=\sum c_j t^j$ and set $B_{-1}=B_n=0$. Comparing coefficients gives $B_{j-1}-AB_j=c_jI$.

Left-multiply by $A^j$ and sum from $0$ to $n$. The left side telescopes to zero, so $\sum c_j A^j=0$. This proves the identity without substituting matrices into polynomials with noncommuting matrix coefficients.

Over a field choose the monic annihilator of least degree from @[the minimal polynomial definition]cu:algebra:final-exam-prep:group-theory:s1-4:df:minimal-polynomial. Divide any annihilator by it by subtracting leading multiples until the remainder has smaller degree. The remainder still annihilates $A$, so it must vanish by minimality. In size zero the convention $\chi_A=m_A=1$ works since the identity operator on the zero space is the zero operator.
