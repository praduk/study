**Strategy.** Factor out a generator via an ideal quotient, then reduce modulo a variable to test a proposed product.

**(i)** Take $J=\{r\in R:ar\in I\}$. It is closed under subtraction and multiplication by arbitrary elements of $R$ because $I$ is an ideal (@[the ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal). Every $i\in I\subseteq(a)$ is $ar$ with $r\in J$; conversely $aJ\subseteq I$. Since the ring is commutative, $(a)J=aJ$ by @[ideal sums and products]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations.

**(ii)** Set $I=(x)$, $A=(x,y)$. If $AJ=(x)$, then $yj\in(x)$ for all $j\in J$. Reducing modulo $x$ leaves $y\bar j=0$ in the domain $\C[y]$, so $J\subseteq(x)$ (@cu:algebra:final-exam-prep:ring-theory:s9-1:th:coefficient-reduction, @cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree). Thus $AJ\subseteq(x^2,xy)=x(x,y)$, which does not contain $x$: cancellation would give $1\in(x,y)$, impossible on evaluation at $(0,0)$. This contradicts $AJ=I$.

**Definitions and results used** · @[Principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal · @[Multivariable polynomial ring]cu:algebra:final-exam-prep:ring-theory:s9-1:df:multivariate
