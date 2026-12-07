### Translate the polynomial to expose a common prime

Since $19$ is prime, its @[cyclotomic polynomial]cu:algebra:final-exam-prep:ring-theory:s9-4:th:cyclotomic-factorization is $\Phi_{19}(x)=1+x+\cdots+x^{18}=(x^{19}-1)/(x-1)$. Substitute $x+1$ for $x$. The denominator becomes $x$ and the @[constant terms]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions in the numerator cancel, giving by the @[binomial theorem]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial

$$
h(x)=\Phi_{19}(x+1)=\frac{(x+1)^{19}-1}{x}
=\sum_{j=1}^{19}\binom{19}{j}x^{j-1}.
$$

The coefficient at $j=19$ is $1$ and the constant term at $j=1$ is $19$. For $1\le j<19$, use $j\binom{19}{j}=19\binom{18}{j-1}$. The integer prime $19$ divides the right side and does not divide $j$, so @[Euclid's lemma]cu:algebra:final-exam-prep:th:euclid-prime-divisor gives $19\mid\binom{19}{j}$.

### Apply Eisenstein over the Gaussian integers

Our desired @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field is $\Q(i)$, the @[fraction field]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field of $\Z[i]$. Real and imaginary rational parts can always be written over a common integer denominator, which shows why this is the correct fraction field. The @[Gaussian integers are Euclidean]cu:algebra:final-exam-prep:ring-theory:s8-1:th:gaussian-division, hence a @[UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition. Moreover $19\equiv3\bmod4$, so the @[Gaussian prime criterion]cu:algebra:final-exam-prep:ring-theory:s8-3:th:gaussian-primes says $19$ remains prime in $\Z[i]$.

Here is a direct check of the prime condition in that criterion. Reducing both integer coordinates modulo $19$ gives $\Z[i]/(19)\cong\F_{19}[T]/(T^2+1)$. A root of $T^2+1$ would have multiplicative order four, since its square would be $-1\ne1$. Its order would have to divide $18=|\F_{19}^{\times}|$, which four does not. Thus the quadratic is irreducible, the quotient is a field, and $(19)$ is prime.

All the integer divisibilities just proved still hold in $\Z[i]$. The leading $1$ is not divisible by $19$, and the constant $19$ is not divisible by $19^2$ there: the quotient would be $1/19$, which is not a @[Gaussian integer]cu:algebra:final-exam-prep:ring-theory:s7-1:df:quadratic-integers. Thus @[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein proves the @[monic]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree $h$ irreducible in $\Z[i][x]$. Since $h$ is primitive, @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility gives @[irreducibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element in $\Q(i)[x]$. A factorization of $\Phi_{19}$ over that field would survive @[translation]cu:algebra:final-exam-prep:ring-theory:s9-4:th:polynomial-translation and factor $h$. Therefore $\Phi_{19}$ is irreducible over $\Q(i)$.
