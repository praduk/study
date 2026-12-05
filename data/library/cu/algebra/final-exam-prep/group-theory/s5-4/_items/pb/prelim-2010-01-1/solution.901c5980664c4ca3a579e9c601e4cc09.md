**Strategy.** Restrict conjugation to each cyclic subgroup. Its automorphism group is abelian, which forces every commutator to centralize each chosen generator.

1. **Restrict conjugation.** Fix any $x\in G$. Since $K=\langle x\rangle$ is normal by hypothesis, conjugation restricts to a homomorphism $G\to\Aut(K)$ whose kernel is $C_G(K)$ (@[the conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal and @[normalizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer).

2. **Identify an abelian target.** The target is abelian: for finite $K$ use @cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut; for infinite $K$ each automorphism sends a generator to $x$ or $x^{-1}$ by @[orders of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders. A homomorphism into an abelian group kills all commutators by @cu:algebra:final-exam-prep:group-theory:s3-1:th:abelianization.

3. **Locate every commutator.** Thus $[G,G]$ centralizes $x$. Since $x$ was arbitrary, $[G,G]\le Z(G)$, and every commutator with an element of $[G,G]$ is the identity by @cu:algebra:final-exam-prep:group-theory:s5-4:df:commutators.
