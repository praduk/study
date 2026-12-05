**Strategy.** Factor each nonzero series as a power of the variable times a unit and minimize that exponent in the ideal.

**(a)** A product has constant coefficient equal to the product of its constant coefficients (@cu:algebra:final-exam-prep:ring-theory:s7-2:df:series-definitions), so a unit must have $a_0\ne0$. Conversely choose $b_0=a_0^{-1}$ and $b_n=-a_0^{-1}\sum_{i=1}^n a_i b_{n-i}$ for $n\ge1$. The coefficient equations give $(\sum a_i x^i)(\sum b_i x^i)=1$.

**(b)** The first nonzero coefficient of a product of two nonzero series is the product of their first nonzero coefficients; this proves the domain property. Each nonzero series with first nonzero exponent $k$ is $x^k$ times a unit by (a). In a nonzero ideal choose a series with least such $k$. Multiplying by the inverse unit shows $x^k$ belongs to the ideal; all other elements are multiples of $x^k$.

Hence the ideal is $(x^k)$, while the zero ideal is $(0)$. This is exactly @cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh.

**Definitions and results used** · @[Units of a formal power series ring]cu:algebra:final-exam-prep:ring-theory:s7-2:th:series-unit · @[Principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal
