Since $19$ is prime, $\Phi_{19}(x)=(x^{19}-1)/(x-1)$: its roots are exactly the nonidentity nineteenth roots of unity. Translate by one:

$$
\Phi_{19}(x+1)=\sum_{j=1}^{19}\binom{19}{j}x^{j-1}.
$$

The leading coefficient is $1$, each lower coefficient is divisible by $19$, and the constant term is $19$. The integer $19\equiv3\bmod4$ is prime in $\Z[i]$ by @cu:algebra:final-exam-prep:ring-theory:s8-3:th:gaussian-primes, so $(19)$ is prime and $19\notin(19)^2$ there. By @[Eisenstein’s criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein the translated polynomial is irreducible in $\Z[i][x]$; by @cu:algebra:final-exam-prep:ring-theory:s8-1:th:gaussian-division, @cu:algebra:final-exam-prep:ring-theory:s8-3:th:pid-ufd and @[Gauss’s lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:gauss it is irreducible over the fraction field $\Q(i)$. Translation is invertible, so the same holds for $\Phi_{19}(x)$.

The expansion used here follows from the @[binomial theorem for commuting elements]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial.

The complex roots of unity used in this calculation are defined in @[the group examples]cu:algebra:final-exam-prep:group-theory:s1-1:df:group-examples.
