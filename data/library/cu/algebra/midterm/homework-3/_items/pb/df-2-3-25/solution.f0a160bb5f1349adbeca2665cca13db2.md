**Cyclic case.** Write $G=\langle g\rangle$. Since $\gcd(k,n)=1$, $g^k$ also generates $G$. Thus every element has the form $(g^k)^j=(g^j)^k$.

**Arbitrary finite group.** Choose integers $u,v$ with $uk+vn=1$. For $x\in G$, @[Exercise 1.7.19]cu:algebra:midterm:homework-2:pb:df-1-7-19 applied to $\langle x\rangle$ gives $|x|\mid n$, so $x^n=1$. Then $(x^u)^k=x^{1-vn}=x$. This supplies a preimage for every $x$, even when the power map is not a homomorphism.

**Uses** · @[periods of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents · @[orders of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders · @[Bézout’s identity]cu:algebra:prelim:th:bezout-identity
