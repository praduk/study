**(a)** In $\C$ take $\zeta=e^{2\pi i/11}$. For $z\ne0$ put $t=z+z^{-1}$. Direct multiplication gives

$$
z^5f(z+z^{-1})=1+z+\cdots+z^{10}.
$$

One way to verify the expansion is to put $u_j=z^j+z^{-j}$ and use $u_0=2,u_1=t$, $u_{j+1}=t u_j-u_{j-1}$; adding $1+u_1+\cdots+u_5$ gives $f(t)$. For $z=\zeta^k$, $1\le k\le5$, the geometric sum is zero. Hence the roots are $2\cos(2\pi k/11)$ for $k=1,\ldots,5$. They are distinct because cosine is strictly decreasing on $(0,\pi)$, and a degree-five polynomial has at most five distinct roots (divide successively by their @[linear factors]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small). These answers also have an intrinsic expression in $K$: if $t$ denotes the given root, the other four are $u_2(t),\ldots,u_5(t)$ by the same recurrence.

**(b)** Shift the variable:

$$
f(x+2)=x^5+11x^4+44x^3+77x^2+55x+11 .
$$

All lower coefficients are divisible by $11$, and the constant is not divisible by $11^2$. @[Eisenstein and invariance under shifts]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein prove irreducibility of $f$.
