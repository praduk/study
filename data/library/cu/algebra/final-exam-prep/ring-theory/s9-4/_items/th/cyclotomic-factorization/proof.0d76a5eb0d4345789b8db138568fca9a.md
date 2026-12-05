**Factor over the complex numbers.** The $n$ distinct numbers $e^{2\pi i j/n}$, $0\le j<n$, are zeros of $X^n-1$. Successive applications of the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem give their full product because the polynomial is monic of degree $n$. Their multiplicative orders divide $n$; grouping by exact order yields the formula.

**Recover integer coefficients.** Induct on $n$, starting with $\Phi_1=X-1$. The product of the factors for proper divisors is monic and lies in $\mathbb Z[X]$ by induction. @[Division by a monic polynomial]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division keeps the quotient and remainder in $\mathbb Z[X]$. Over $\mathbb C[X]$ the factorization shows that the quotient is $\Phi_n$ and the remainder is zero. Uniqueness of division proves $\Phi_n\in\mathbb Z[X]$.

**Prime index.** For $n=p$ the divisors are $1,p$. Dividing $X^p-1$ by $X-1$ gives the claimed geometric sum.
