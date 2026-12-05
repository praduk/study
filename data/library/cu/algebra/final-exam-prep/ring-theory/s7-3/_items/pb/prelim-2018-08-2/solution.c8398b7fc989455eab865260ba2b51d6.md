**Strategy.** Recognize the units from their constant terms, then choose a series of least order in the ideal.

**(a)** By @cu:algebra:final-exam-prep:ring-theory:s7-2:df:series-definitions the constant term of a product is the product of the constant terms, so a unit must have nonzero constant term. For $a_0\ne0$, define $b_0=a_0^{-1}$ and $b_n=-a_0^{-1}\sum_{i=1}^n a_i b_{n-i}$ recursively. The product with $\sum b_ix^i$ then has constant term $1$ and all higher coefficients zero.

**(b)** Choose a nonzero series of smallest order $k$ in the ideal $I$. Its quotient by $x^k$ has nonzero constant coefficient, so is a unit by (a). Multiplication by the inverse gives $x^k\in I$ by @[the ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal. Every other member has order at least $k$ or is zero, so is divisible by $x^k$.

Hence $I=(x^k)$, and $k=0$ would give $I=K[[x]]$, contrary to properness.

**Definitions and results used** · @[Units of a formal power series ring]cu:algebra:final-exam-prep:ring-theory:s7-2:th:series-unit
