**Strategy.** Represent multiplication by a generator of the larger field’s unit group. An eigenvalue in the smaller field would force this generator to belong to that field.

1. **Embed the multiplicative group.** **(a)** In an $\F_p$-basis of $\F_{p^2}$, multiplication by $a\ne0$ gives a $2\times2$ matrix $L_a$. It is invertible with inverse $L_{a^{-1}}$, and $L_aL_b=L_{ab}$. Evaluating at $1$ shows $L_a$ is the identity only when $a=1$, so this is an embedding (@[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups, @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso).

2. **Choose an element of the required order.** By @cu:algebra:final-exam-prep:group-theory:s5-2:th:early-finite-unit-cycle choose a generator $a$ of the field's $p^2-1$ units. Its image has the same order.

3. **Exclude a base-field eigenvalue.** **(b)** Use that same $L_a$. Since $p^2-1>p-1$, $a\notin\F_p$. If $L_a$ had an eigenvalue $\lambda\in\F_p$, some nonzero $v\in\F_{p^2}$ would satisfy $av=\lambda v$. Cancelling $v$ in the field gives $a=\lambda$, impossible.

4. **Conclude about Jordan form.** A Jordan form over $\F_p$ is upper triangular with its eigenvalues on the diagonal, and conjugation is change of basis, which preserves eigenvalues: an eigenvector $v$ goes to $Sv$ under $A\mapsto SAS^{-1}$. Thus the indicated matrix cannot be conjugate to such a form over $\F_p$. For the precise form of a Jordan block in (b), see @[the matrix definitions]cu:algebra:final-exam-prep:group-theory:s1-4:df:jordan-block.

The @[Jordan-form obstruction over the coefficient field]cu:algebra:final-exam-prep:group-theory:s1-4:th:jordan-split-necessary gives this same conclusion directly.
