**(a) Recover the roots from the given cosine.** Set $\zeta=e^{2\pi i/11}$. For a nonzero complex $z$, write $t=z+z^{-1}$ and $u_j=z^j+z^{-j}$. Multiplication gives $u_0=2$, $u_1=t$, $u_{j+1}=tu_j-u_{j-1}$. Substituting successively for $j=1,2,3,4$ gives $1+u_1+\cdots+u_5=f(t)$, or equivalently

$$
z^5 f(z+z^{-1})=1+z+\cdots+z^{10}.
$$

**Count the roots.** For $z=\zeta^k$, $1\le k\le5$, the geometric sum on the right is zero because $z^{11}=1$ and $z\ne1$. Thus the roots are $2\cos(2\pi k/11)$ for $k=1,\ldots,5$. They are distinct because cosine is strictly decreasing on $(0,\pi)$. Five distinct roots exhaust a degree-five polynomial: successively divide by the distinct linear factors using the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem. In the given splitting field, the same roots are $u_k(t)$ evaluated from the recurrence at the given root $t=2\cos(2\pi/11)$.

**(b) Translate by two.** Expanding gives

$$
f(x+2)=x^5+11x^4+44x^3+77x^2+55x+11.
$$

Apply @[Eisenstein’s criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at 11. The leading coefficient is one, every lower coefficient is divisible by 11, and $11^2$ does not divide the constant term. The @[translation of the variable]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation gives the same irreducibility over $\mathbb Q$ for $f$.
