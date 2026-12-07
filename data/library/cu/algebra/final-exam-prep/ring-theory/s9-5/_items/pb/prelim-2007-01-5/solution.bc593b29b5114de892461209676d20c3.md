### (i) Reduce powers and find the inverse of $\alpha$

In $\F_3$ the three possible inputs $0,1,-1$ all satisfy $a^3=a$. Hence $p(a)=-1\ne0$ for each, and the @[cubic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small proves $p$ @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element. It is therefore the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:df:minimal-polynomial of $\alpha$. By @[division with remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form, each @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions in $\alpha$ has a unique expression $a+b\alpha+c\alpha^2$: if two such expressions agreed, their difference would be a polynomial of degree below three vanishing at $\alpha$, so would be zero. This uniqueness will show that each expression below has the requested minimum degree.

The relation $p(\alpha)=0$ reads $\alpha^3-\alpha=1$. Factoring out $\alpha$ gives $\alpha(\alpha^2-1)=1$, so $\boxed{\alpha^{-1}=\alpha^2-1}$.

### (ii) Find the other roots of $p$

For $c\in\F_3$ we have $(\alpha+c)^3=\alpha^3+c^3$ by the @[power identity in characteristic three]cu:algebra:final-exam-prep:ring-theory:s7-2:th:frobenius-powers. Thus $p(\alpha+c)=p(\alpha)+c^3-c=0$. The three choices of $c$ give @[distinct roots]cu:algebra:final-exam-prep:ring-theory:s9-1:df:root-factorization since subtracting $\alpha$ from each translate recovers its chosen constant among the three @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field constants. By the @[degree bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound these exhaust the cubic. The two others are $\boxed{\alpha+1,\ \alpha-1}$.

### (iii) Determine the minimal polynomial of $\alpha^2$

Write $\beta=\alpha^2$. The identity from (i) is $\alpha(\beta-1)=1$. Square it and expand in characteristic three:

$$
1=\beta(\beta-1)^2=\beta^3-2\beta^2+\beta=\beta^3+\beta^2+\beta.
$$

Thus $q(T)=T^3+T^2+T-1$ vanishes at $\beta$. Its values at $0,1,-1$ are $-1,2,-2$ respectively, all nonzero modulo three. The cubic root test makes $q$ irreducible. Being @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree and vanishing at $\beta$, it is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test.

### (iv) Find the other roots of $q$

For each root $r$ of $p$, the same relation $r(r^2-1)=1$ shows that $q(r^2)=0$. Squaring the two other roots from (ii) gives

$$
(\alpha+1)^2=\alpha^2-\alpha+1,\qquad
(\alpha-1)^2=\alpha^2+\alpha+1.
$$

Here $2=-1$ in $\F_3$. These two expressions and $\alpha^2$ have different coefficients in their unique reduced forms. They therefore give three distinct roots, all that a cubic can have. Each displayed square has coefficient $1$ on $\alpha^2$. If it equaled $a+b\alpha$, subtracting would give a nonzero quadratic vanishing at $\alpha$, contradicting the cubic minimal polynomial in (i). Thus degree two really is necessary.
