**1. Translate to expose divisibility.** By the @[prime-index cyclotomic formula]cu:algebra:final-exam-prep:ring-theory:s9-4:th:cyclotomic-factorization, $\Phi_{19}(x)=(x^{19}-1)/(x-1)$. By the @[binomial theorem]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial,

$$
\Phi_{19}(x+1)=\frac{(x+1)^{19}-1}{x}
=\sum_{j=1}^{19}\binom{19}{j}x^{j-1}.
$$

**2. Check the prime in the correct coefficient ring.** The ring $\mathbb Z[i]$ is Euclidean by @[Gaussian division]cu:algebra:final-exam-prep:ring-theory:s8-1:th:gaussian-division, and $19$ is prime there by the @[Gaussian prime criterion]cu:algebra:final-exam-prep:ring-theory:s8-3:th:gaussian-primes since $19\equiv3\pmod4$. For $1\le j<19$, $j\binom{19}{j}=19\binom{18}{j-1}$ and $19\nmid j$, so @[Euclid’s lemma]cu:algebra:final-exam-prep:th:euclid-prime-divisor shows that $19\mid\binom{19}{j}$ in $\mathbb Z$. These coefficients are therefore divisible by $19$ in $\mathbb Z[i]$ as well.

**3. Apply Eisenstein and undo the translation.** The leading coefficient is one and the constant coefficient is exactly 19. The latter is not a multiple of $19^2$ in $\mathbb Z[i]$, since $1/19\notin\mathbb Z[i]$. @[Eisenstein’s criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein and the @[primitive polynomial criterion]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility give irreducibility over $\operatorname{Frac}(\mathbb Z[i])=\mathbb Q(i)$. The @[translation of the variable]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation preserves irreducibility, proving the claim for $\Phi_{19}(x)$.
