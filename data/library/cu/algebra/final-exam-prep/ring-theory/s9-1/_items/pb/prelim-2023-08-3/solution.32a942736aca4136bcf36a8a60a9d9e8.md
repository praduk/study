### Show that the ideal is proper

By the definition of a @[generated ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max, the elements of $(x,y)$ are precisely the @[polynomials]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $xu+yv$ with $u,v\in\Q[x,y]$. Every such polynomial takes the value zero at $(0,0)$. The constant polynomial $1$ takes the value one, so $1\notin(x,y)$.

### Determine what a single generator would have to divide

Suppose $(x,y)$ were a @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $(h)$. Since both $x$ and $y$ belong to it, there would be polynomials $u,v$ such that $x=hu$ and $y=hv$. All three factors $h,u,v$ are nonzero.

First view $x=hu$ as an equation of polynomials in $y$ with coefficients in $\Q[x]$. The left side is constant **in $y$**, so @[degree additivity over a domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree gives $0=\deg_y h+\deg_y u$. Both degrees are nonnegative, hence $h$ contains no $y$. Now view $y=hv$ as an equation in $x$ over $\Q[y]$. The same argument gives $\deg_x h=0$.

Thus $h$ is a nonzero rational constant. Its reciprocal belongs to $\Q[x,y]$, so $(h)$ contains $1=h^{-1}h$. This contradicts the first paragraph. Therefore $(x,y)$ cannot be principal.
