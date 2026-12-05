**Strategy.** Use the diagonal map to split the triangular group. Locate each prime-power subgroup in the unipotent or the diagonal factor and bound its normalizer index.

1. **Split the diagonal map.** **(a)** Write $T,D,U$ for these groups (@cu:algebra:final-exam-prep:group-theory:s2-1:df:example-subgroups). Taking the diagonal gives a surjective homomorphism $T\to D$ because diagonal entries of triangular matrices multiply coordinatewise. Its kernel $U$ is normal, $D\cap U=1$, and every $t\in T$ equals $(t d^{-1})d$ for its diagonal $d$. Therefore $T=U\rtimes D$ by @[the internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split.

2. **Count the characteristic-prime part.** **(b)** Write $|F|=p^f$ (@cu:algebra:final-exam-prep:group-theory:s1-4:th:finite-field-order). Then $|U|=|F|^{n(n-1)/2}$ and $|D|=(|F|-1)^n$, by choosing the free entries. If $p$ divides $|T|$, $U$ is its normal Sylow $p$-subgroup, giving $1=p^0$.

3. **Locate a Sylow subgroup at a different prime.** For $q\ne p$ take a Sylow $q$-subgroup $Q$ in $D$. Since $[T:D]=|U|$ is prime to $q$, $Q$ is also Sylow in $T$.

4. **Bound its normalizer index.** The abelian $D$ centralizes $Q$, so $D\le N_T(Q)$. The Sylow number $[T:N_T(Q)]$ therefore divides $[T:D]$, a power of $p$. See @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal and @[normalizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer and @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.
