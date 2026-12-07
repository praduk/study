### (a) Construct a rational operator of order $p$

Write $\Phi_p(t)=1+t+\cdots+t^{p-1}$. On a basis $e_1,\ldots,e_{p-1}$ of $\Q^{p-1}$ define $A e_i=e_{i+1}$ for $i<p-1$, and let $A e_{p-1}=-(e_1+\cdots+e_{p-1})$. These images specify a unique rational matrix. Its first $p-1$ iterates starting at $e_1$ are $e_1,Ae_1,\ldots,A^{p-2}e_1=e_{p-1}$, and the next is minus their sum. Hence $\Phi_p(A)e_1=0$. Since $\Phi_p(A)$ commutes with every power of $A$, it also kills each $A^j e_1$, thus every basis vector. Therefore $\Phi_p(A)=0$.

Using $(t-1)\Phi_p(t)=t^p-1$ gives $A^p-I=(A-I)\Phi_p(A)=0$. This makes $A$ invertible, with inverse $A^{p-1}$. For $p>2$ we have $Ae_1=e_2\ne e_1$, and for $p=2$ the construction gives $A=[-1]$. Thus $A\ne I$ in both cases, and its @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order must be $p$ since $p$ is prime.

### (b) Why a smaller rational space cannot contain such an operator

Suppose $A$ has order $p$ on $\Q^k$. Since $A\ne I$, choose $u$ with $v=(A-I)u\ne0$. The same polynomial identity gives

$$
\Phi_p(A)v=(A^p-I)u=0.
$$

By the @[cyclotomic cyclic-basis theorem]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclotomic-cyclic-basis, the $p-1$ vectors $v,Av,\ldots,A^{p-2}v$ are @[linearly independent]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-independence. To see why the degree matters, any dependence would give a nonzero polynomial $h$ of degree at most $p-2$ with $h(A)v=0$. The @[irreducible polynomial]cu:algebra:final-exam-prep:group-theory:s4-3:th:prime-cyclotomic-irreducibility $\Phi_p$ has degree $p-1$, so it is coprime to $h$. A polynomial Bézout identity $b h+c\Phi_p=1$, evaluated at $A$ and applied to $v$, would give the explicit contradiction

$$
v=b(A)h(A)v+c(A)\Phi_p(A)v=0+0=0.
$$

A $k$-dimensional space cannot contain $p-1$ independent vectors unless $k\ge p-1$. This proves the lower bound, attained in (a).
