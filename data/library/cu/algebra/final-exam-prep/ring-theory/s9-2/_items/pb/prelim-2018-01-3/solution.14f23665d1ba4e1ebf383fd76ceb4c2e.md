**Strategy.** Remove the lowest power of the variable, divide the ordinary polynomial parts, and compare widths.

**Normalize the exponents.** Every nonzero element is uniquely $x^\ell A$ with $A\in k[x]$, $A(0)\ne0$, and $\ell=L(p)$. Thus its width $N(p)$ is $\deg A$ and it is unchanged by multiplying by any integral power of $x$.

**Divide the ordinary polynomial parts.** For $f=x^i A$, $g=x^j B\ne0$, divide in $k[x]$ by @[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division to write $A=BQ+T$ with $T=0$ or $\deg T<\deg B$. Then

$$
f=g(x^{i-j}Q)+x^iT.
$$

The remainder is zero or has width $N(T)=\deg T-L(T)\le\deg T<\deg B=N(g)$. The dividend $0$ has exact division. Also widths add under nonzero products because the highest and lowest coefficients multiply without vanishing (@[degree additivity]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree and @[additivity of the lowest exponent]cu:algebra:final-exam-prep:ring-theory:s7-2:df:formal-laurent-series). The subring of $k(x)$ is a domain, so these facts verify @cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.
