### (a) Rewrite the parity condition in integer coordinates

Put $\eta=(1+\sqrt{-3})/2$. The advantage of $\eta$ is that

$$
\frac{a+b\sqrt{-3}}2=\frac{a-b}{2}+b\eta.
$$

The parity condition says exactly that $(a-b)/2$ is an integer. Conversely $m+n\eta$ with $m,n\in\Z$ comes from $a=2m+n$, $b=n$, which satisfy that condition. Thus $R=\{m+n\eta:m,n\in\Z\}$. The expression is unique: equality of imaginary parts determines $n$, and then equality of real parts determines $m$.

This set contains $1$ and is closed under subtraction. To check multiplication, first reduce the coefficient of $ns$ using
$$
\eta^2=\frac{1+2\sqrt{-3}-3}{4}
=\frac{-1+\sqrt{-3}}{2}=\eta-1.
$$
The term $(n\eta)(s\eta)=ns(\eta-1)$ now contributes $-ns$ to the constant and $ns$ to the coefficient of $\eta$. Thus

$$
(m+n\eta)(r+s\eta)=(mr-ns)+(ms+nr+ns)\eta.
$$

Both new coefficients are integers. These checks prove $R$ is a @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring of $\C$.

### (b) Identify the quotient by $2R$

An element of $2R$ has both integer coordinates even, and any element with both coordinates even is twice an element of $R$. Thus the classes modulo $2R$ are represented uniquely by $0,1,\eta,1+\eta$. Write $\bar\eta$ for the class of $\eta$. The relation $\eta^2-\eta+1=0$ becomes $\bar\eta^2+\bar\eta+1=0$ in @[characteristic two]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic.

@[Evaluation]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism at $\bar\eta$ therefore gives a homomorphism

$$
\F_2[t]/(t^2+t+1)\longrightarrow R/(2).
$$

It is well defined since adding a multiple of $t^2+t+1$ does not change the value. It is onto since $0,1,t,1+t$ reach the four classes above. The source itself has four elements by @[division with remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division, since its representatives are precisely the @[polynomials]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions of degree below two. Hence this map is @[bijective]cu:algebra:final-exam-prep:df:map-properties.

The polynomial $t^2+t+1$ takes value one at both $0$ and $1$. It is therefore @[irreducible]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small. Each nonzero representative in the quotient is coprime to this quadratic, so a @[Bézout identity]cu:algebra:final-exam-prep:ring-theory:s8-2:th:pid-bezout gives it a multiplicative inverse modulo the quadratic. Thus $R/(2)$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field, and the @[maximal ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field proves $(2)$ maximal.
