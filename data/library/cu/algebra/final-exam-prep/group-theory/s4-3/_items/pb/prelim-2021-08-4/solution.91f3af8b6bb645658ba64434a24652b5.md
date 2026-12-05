**Strategy.** Build a matrix by shifting a basis subject to the prime cyclotomic relation. For minimality show that a nonfixed vector forces enough independent iterates.

1. **Construct a shift on a basis.** **(a)** On the standard basis $e_1,\ldots,e_{p-1}$ let $A e_i=e_{i+1}$ for $i<p-1$ and $A e_{p-1}=-(e_1+\cdots+e_{p-1})$. Write $\Phi_p(t)=1+\cdots+t^{p-1}$. Then $\Phi_p(A)e_1=0$; since all basis vectors are iterates of $e_1$, $\Phi_p(A)=0$.

2. **Verify its order.** Multiplication by $A-I$ gives $A^p=I$. Thus $A$ is invertible, and $A\ne I$ (also for $p=2$, when $A=[-1]$). Its @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order must be $p$.

3. **Bound every possible dimension.** **(b)** For any $A$ of order $p$, choose $u$ with $v=(A-I)u\ne0$, possible since $A\ne I$. Then $\Phi_p(A)v=(A^p-I)u=0$. By the @[cyclotomic cyclic-basis theorem]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclotomic-cyclic-basis, $v,Av,\ldots,A^{p-2}v$ are independent. Hence $k\ge p-1$.
