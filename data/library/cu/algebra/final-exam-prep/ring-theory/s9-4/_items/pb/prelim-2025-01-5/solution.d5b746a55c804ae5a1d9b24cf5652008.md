### Assuming the sum is rational gives two polynomials for one root

Let $\alpha=\sqrt[q]{p}$ and $\beta=\sqrt[p]{q}$. Suppose $s=\alpha+\beta\in\Q$. We know $\alpha^q=p$, so $\alpha$ is a root of $F(x)=x^q-p$. Since $s-\alpha=\beta$, it is also a root of

$$
H(x)=(s-x)^p-q.
$$

The assumption $s\in\Q$ matters here: it puts the coefficients of *both* polynomials in the same @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms $\Q[x]$.

### Compare their irreducible degrees

@[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein at $p$ proves $F$ irreducible. Its @[leading coefficient]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree is one, its intermediate coefficients are zero, and its @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is divisible by $p$ but not by $p^2$. The same argument at $q$ proves $x^p-q$ irreducible. @[Substitution]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism $x\mapsto s-x$ carries the latter to $H$ and is its own inverse. If $H$ @[split]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element into factors of positive degree, substituting $s-x$ in those factors would split $x^p-q$ into factors of the same positive degrees. Thus $H$ is also irreducible.

Since $F$ is monic and irreducible with $F(\alpha)=0$, it is the @[minimal polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:rk:min-polynomial-test of $\alpha$. Every polynomial in $\Q[x]$ vanishing at $\alpha$ is divisible by $F$, so $F\mid H$. An irreducible $H$ cannot have a nonconstant proper factor. Hence $F$ and $H$ would differ only by a nonzero constant and have the same degree. Their degrees are $q$ and $p$, respectively, contradicting the hypothesis that the @[primes]cu:algebra:final-exam-prep:df:integer-prime are distinct. Therefore the sum is @[irrational]cu:algebra:final-exam-prep:df:number-systems.
