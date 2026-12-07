### (i) Check separability with the derivative

The variable here is $x$, so $t\in F$ is a coefficient. The derivative of $g=x^p-x+t$ is $px^{p-1}-1=-1$ in characteristic $p$. If $g$ had a @[repeated root]cu:algebra:final-exam-prep:ring-theory:s9-1:df:root-factorization $\alpha$, then $(x-\alpha)^2$ would divide $g$ in its splitting field. By the product rule, $x-\alpha$ would then divide $g'$ as well in that case. This is impossible for the nonzero constant $-1$. Hence $g$ has only simple roots, which is the required @[separability criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative.

### (ii) Describe every root as a translate

Let $\alpha$ be any root in a splitting field. For $b\in\F_p$ the @[Frobenius identity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers gives $(\alpha+b)^p=\alpha^p+b^p$. The power map fixes $1$ and preserves addition, so it fixes every element of $\F_p$, all of which are sums of copies of $1$. Therefore

$$
g(\alpha+b)=\alpha^p+b^p-\alpha-b+t=g(\alpha)=0.
$$

In particular $\alpha+1$ is a root. Distinct $b$ give distinct translates, since subtracting $\alpha$ recovers $b$. These are $p$ distinct roots of a degree-$p$ @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions and hence all of them by the @[root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

### (iii) Rule out a rational-function root

Suppose $a/b\in\F_p(t)$ were a root. Choose relatively prime $a,b\in\F_p[t]$ with $b\ne0$, as allowed by @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean. Substitute $x=a/b$. Multiplying the three terms $(a/b)^p$, $-a/b$, and $t$ by $b^p$ gives, respectively, $a^p$, $-ab^{p-1}$, and $tb^p$. Thus

$$
a^p-ab^{p-1}+tb^p=0.
$$

Since $p\ge2$, the last two terms are multiples of $b$. Thus $b\mid a^p$. Any @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element of a nonconstant $b$ would divide $a^p$ and hence $a$, by @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition. This contradicts coprimality, so $b$ is a nonzero constant and the root would already be a polynomial $u\in\F_p[t]$.

Such a polynomial must satisfy $u^p-u=-t$. A constant gives zero on the left because constants satisfy $u^p=u$. If $\deg u=d>0$, then $\deg u^p=pd>d$ by @[degree additivity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree, so the @[leading term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree of $u^p$ survives the subtraction. The left side has degree $pd\ge2$, while the right side has degree one. Neither case works, proving that $g$ has no root in $F$.
