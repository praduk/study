**1. Remove the polynomials with a linear factor.** In $\mathbb F_2[x]$ a quartic is monic. For irreducibility, $f(0)$ and $f(1)$ must both be one by the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem. Thus the constant term is one and the total number of nonzero coefficients is odd. These restrictions leave

$$
\begin{gathered}
x^4+x+1,\quad x^4+x^2+1,\quad x^4+x^3+1,\\
x^4+x^3+x^2+x+1.
\end{gathered}
$$

**2. Test the only remaining factor pattern.** With no linear factor, a reducible quartic must be a product of two irreducible quadratics. The @[low-degree root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small gives exactly one monic irreducible quadratic over $\mathbb F_2$: testing zero forces its constant term to be one and testing one forces its linear coefficient to be one. Its square is $(x^2+x+1)^2=x^4+x^2+1$.

**3. Read off the list.** Only the second candidate is that square. The three irreducibles are $x^4+x+1$, $x^4+x^3+1$ and $x^4+x^3+x^2+x+1$.
