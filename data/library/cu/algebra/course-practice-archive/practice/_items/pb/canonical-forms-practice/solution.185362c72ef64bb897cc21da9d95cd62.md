Write $C(f)$ for the @[companion matrix]cu:algebra:course-practice-archive:linear-algebra:df:canonical-data of $f$. By the @[rational canonical form theorem]cu:algebra:course-practice-archive:linear-algebra:th:smith-rational, the nonconstant monic invariant factors form a divisibility chain with product $t^4-1$. Conversely, each such chain gives a form by taking the block diagonal of its companion matrices.

**Over $\F_3$.** The factorization is $(t-1)(t+1)(t^2+1)$. The quadratic has no root in $\F_3$, so it is @[irreducible]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small. All three factors occur once. If there were two invariant factors, any irreducible divisor of the first would also divide the second, contradicting squarefreeness. The only form is $C(t^4-1)$.

**Over $\F_2$.** Set $u=t-1$. Here $t^4-1=u^4$. Each invariant factor is a positive power of $u$, so its exponents give a nondecreasing list of positive integers summing to four. The five possible lists of invariant factors are

- $(u^4)$,
- $(u,u^3)$,
- $(u^2,u^2)$,
- $(u,u,u^2)$,
- $(u,u,u,u)$.

For each row, take one companion block per listed polynomial. The divisibility chains differ, so the five forms are pairwise nonsimilar.

**A single invariant factor.** In a companion basis the first vector is @[cyclic]cu:algebra:course-practice-archive:linear-algebra:df:canonical-data. Thus $v,Av,\ldots,A^{n-1}v$ is a basis in the original space for a suitable $v$. Write $Bv=p(A)v$ in that basis with $\deg p<n$, allowing $p=0$. Since $B$ commutes with $A$, for $0\le j<n$ we have $BA^jv=A^jBv=A^jp(A)v=p(A)A^jv$. Therefore $B=p(A)$ on a basis. This proves the @[cyclic centralizer formula]cu:algebra:course-practice-archive:linear-algebra:th:centralizers-and-counts.
