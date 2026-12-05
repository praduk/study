1. **Translate a dependence.** A relation among these vectors is $h(A)v=0$ for a rational polynomial $h$ of degree below $p-1$, using @[evaluation at an operator]cu:algebra:final-exam-prep:group-theory:s1-4:df:operator-polynomials. If $h\ne0$, it is coprime to $\Phi_p$ by @[irreducibility]cu:algebra:final-exam-prep:group-theory:s4-3:th:prime-cyclotomic-irreducibility.

2. **Find a polynomial combination equal to one.** Choose a nonzero $ah+b\Phi_p$ of least degree, scaled to be monic. Dividing either $h$ or $\Phi_p$ by it leaves a remainder of smaller degree that is another such combination. Both remainders vanish, so this common divisor must be one. Apply the identity to $A$ and then $v$ to obtain $v=0$, a contradiction.

3. **Check invariance.** The cyclotomic relation reads $A^{p-1}v=-\sum_{i=0}^{p-2}A^iv$. The images of all listed vectors therefore remain in their span.
