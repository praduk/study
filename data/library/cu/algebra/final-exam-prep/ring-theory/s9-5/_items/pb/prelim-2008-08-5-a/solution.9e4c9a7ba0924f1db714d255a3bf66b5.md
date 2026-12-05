**Strategy.** Compare the polynomial with its translate at their common root and iterate the resulting identity.

**Prove translation invariance.** The polynomials $f(x)$ and $f(x+1)$ both vanish at $\alpha$. They cannot be relatively prime: a Bézout identity would evaluate to $0=1$ (@[polynomial division over a field]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-division and @cu:algebra:final-exam-prep:ring-theory:s8-1:th:euclidean-gcd). Hence irreducibility forces $f\mid f(x+1)$; equality of degrees and leading coefficients gives $f(x+1)=f(x)$.

**Exclude characteristic zero.** Iterating gives roots $\alpha+n$ for all $n\ge0$. In characteristic zero these are infinitely many distinct roots of a nonzero polynomial, contrary to @[the root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound.

So the characteristic is positive, and it must be prime since a field has no zero divisors: if its least positive vanishing integer were $ab$ with $1<a,b<ab$, the two nonzero multiples $a1,b1$ would have zero product. See @cu:algebra:final-exam-prep:group-theory:s1-4:th:finite-field-order for the prime-characteristic argument.

**Definitions and results used** · @[Bézout gcds in a PID]cu:algebra:final-exam-prep:ring-theory:s8-2:th:pid-bezout · @[Translation preserves polynomial irreducibility]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation
