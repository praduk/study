### (a) Multiplication by a field element gives the required matrix

Let $E=\F_{p^2}$. Its dimension over $\F_p$ is two, since a basis of size $d$ would give $p^d$ distinct coordinate vectors. For $a\in E^\times$ let $L_a(v)=av$. Distributivity gives additivity and $a(cv)=c(av)$ for $c\in\F_p$, so this is an $\F_p$-linear map. Its inverse is $L_{a^{-1}}$. Choosing one basis of $E$ for all the maps therefore assigns each $a$ a matrix in the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups $G$.

The assignment preserves multiplication because $L_aL_b(v)=abv=L_{ab}(v)$. It is injective because applying $L_a$ to $1$ recovers $a$. Hence it identifies $E^\times$ with a subgroup of $G$. By @[cyclicity of the multiplicative group of a finite field]cu:algebra:final-exam-prep:group-theory:s5-2:th:early-finite-unit-cycle, choose $a$ generating its $p^2-1$ elements. The matrix of $L_a$ has the same order: $L_a^k=L_{a^k}$ is the identity precisely when $a^k=1$.

### (b) The same matrix has no Jordan form over $\F_p$

This generator $a$ cannot lie in $\F_p$, since an element of $\F_p^\times$ has order at most $p-1<p^2-1$. Suppose its matrix had an @[eigenvalue]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue $\lambda\in\F_p$. The corresponding eigenvector represents a nonzero field element $v\in E$, so the eigenvector equation reads $av=\lambda v$. Multiplying by $v^{-1}$ in $E$ gives $a=\lambda\in\F_p$, a contradiction.

Every @[Jordan block over the prime field]cu:algebra:final-exam-prep:group-theory:s1-4:df:jordan-block has its diagonal scalar as an eigenvalue, as one sees from its first basis vector. A @[change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis preserves eigenvalues: if $Mv=\lambda v$ then $(SMS^{-1})(Sv)=\lambda Sv$, and the same argument applies in reverse using $S^{-1}$. Thus a matrix with no eigenvalue in $\F_p$ cannot be conjugate in $G$ to any @[Jordan form]cu:algebra:final-exam-prep:group-theory:s1-4:df:jordan-form over $\F_p$. This is also the @[Jordan-form obstruction over the coefficient field]cu:algebra:final-exam-prep:group-theory:s1-4:th:jordan-split-necessary.
