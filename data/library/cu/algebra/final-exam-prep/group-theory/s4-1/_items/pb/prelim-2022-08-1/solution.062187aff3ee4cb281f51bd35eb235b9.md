**Strategy.** Partition the set into orbits and reduce the sum of their sizes modulo the prime. Determine exactly which orbits survive.

1. **Bound each orbit size.** The numerical congruence uses a finite $X$ (implicit in the paper) and a finite group of prime-power order. By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits and @[the orbit partition]cu:algebra:final-exam-prep:group-theory:s4-1:th:orbit-partition, each orbit size divides $|G|$ by @[Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. Its size is therefore $1$ or a positive multiple of $p$.

2. **Identify the singleton orbits.** The orbits of size $1$ are exactly the @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set in $X^G$.

3. **Reduce the count modulo the prime.** Sum all orbit sizes modulo $p$; only the singleton orbits contribute, each once. For an infinite set the stated integer congruence has no usual meaning.
