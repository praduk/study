### Describe the elements of the coefficient field

The complex number $\omega$ satisfies $\omega^3=1$ and $\omega\ne1$, so $\omega^2+\omega+1=0$ and $\bar\omega=\omega^{-1}=\omega^2$. These identities let us multiply expressions $a+b\omega$, $a,b\in\Q$, and reduce the result to another expression of that form. They also show that $\bar z=a+b\omega^2$ has this form when $z=a+b\omega$. In particular,

$$
z\bar z
=a^2+ab(\omega+\omega^2)+b^2\omega^3
=a^2-ab+b^2\in\Q.
$$

For $z\ne0$, this number is $|z|^2>0$. Hence $z^{-1}=\bar z/(z\bar z)$ also has the same form. These expressions therefore form a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field containing $\Q$ and $\omega$. Conversely, each expression belongs to $\Q(\omega)$, proving that they describe exactly the coefficient field.

### A root would make four a rational cube

If $z^3=2$ for such a $z$, then conjugating gives $\bar z^3=2$. Multiplying yields $(z\bar z)^3=z^3\bar z^3=2\cdot2=4$. But $z\bar z$ is rational. In the @[prime factorization]cu:algebra:final-exam-prep:th:prime-factorization of a nonzero rational number, the exponent of $2$ is the exponent in its numerator minus that in its denominator. Cubing multiplies this integer by three. The exponent of $2$ in $4$ is two, so no rational cube equals four.

We have ruled out every possible @[root]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree in $\Q(\omega)$. A @[reducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element cubic over a field would have factors of degrees one and two and hence a root. By this @[cubic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small, $x^3-2$ is irreducible.
