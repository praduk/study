### Assuming the sum is rational gives two polynomials for one root

Let $\alpha=\sqrt[q]{p}$ and $\beta=\sqrt[p]{q}$. Suppose $s=\alpha+\beta\in\Q$. We know $\alpha^q=p$, so $\alpha$ is a root of $F(x)=x^q-p$. Since $s-\alpha=\beta$, it is also a root of

$$
H(x)=(s-x)^p-q.
$$

The assumption $s\in\Q$ matters here: it puts the coefficients of *both* polynomials in the same ring $\Q[x]$.

### Compare their irreducible degrees

@[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at $p$ proves $F$ irreducible. Its leading coefficient is one, its intermediate coefficients are zero, and its constant term is divisible by $p$ but not by $p^2$. The same argument at $q$ proves $x^p-q$ irreducible. Substitution $x\mapsto s-x$ carries the latter to $H$ and is its own inverse. If $H$ split into factors of positive degree, substituting $s-x$ in those factors would split $x^p-q$ into factors of the same positive degrees. Thus $H$ is also irreducible.

Since $F$ is monic and irreducible with $F(\alpha)=0$, it is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$. Every polynomial in $\Q[x]$ vanishing at $\alpha$ is divisible by $F$, so $F\mid H$. An irreducible $H$ cannot have a nonconstant proper factor. Hence $F$ and $H$ would differ only by a nonzero constant and have the same degree. Their degrees are $q$ and $p$, respectively, contradicting the hypothesis that the primes are distinct. Therefore the sum is irrational.
