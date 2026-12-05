**Strategy.** Represent each nonzero scalar by multiplication on a vector space over the smaller field. In the concrete example compute the columns using an explicit basis.

1. **Identify the smaller field.** **(a)** Use the usual compatible copy $\F_q\subseteq\F_{q^m}$ implicit in the question. For an explicit description, take the solutions to $u^q=u$ in $\F_{q^m}$. There are $q$ of them: the nonzero ones form the subgroup of order $q-1$ in the cyclic group of order $q^m-1$, since $q-1$ divides $q^m-1$ (@cu:algebra:final-exam-prep:group-theory:s5-2:th:early-finite-unit-cycle and @[subgroups of cyclic groups]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups). They form a field since taking the $q$th power preserves sums and products in the prime characteristic and commutes with inversion.

2. **Determine the dimension.** Over this copy of $\F_q$, a basis of length $d$ gives $q^d$ distinct coefficient tuples, forcing $d=m$ (@cu:algebra:final-exam-prep:group-theory:s1-4:th:finite-field-order).

3. **Embed using multiplication.** For $a\ne0$ the map $L_a(v)=av$ is $\F_q$-linear, invertible with inverse $L_{a^{-1}}$, and $L_aL_b=L_{ab}$. It is faithful since $L_a(1)=a$. Fix a basis and extend each matrix by an identity block of size $n-m$. This is the desired injective homomorphism by @[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups and @cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms.

4. **Construct the concrete field.** **(b)** In $\F_9$ take $i^2=-1$, or construct the field from $\F_3[i]=\{u+vi:u,v\in\F_3\}$. Each nonzero $u+vi$ has inverse $(u-vi)/(u^2+v^2)$, since the only nonzero square in $\F_3$ is $1$.

5. **Choose a generator.** Let $\alpha=1+i$. Then $\alpha^2=2i$, $\alpha^4=-1$, and $\alpha^8=1$, so $\alpha$ has order eight and generates all the units by @[cyclic exponent arithmetic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents.

6. **Read off its matrix.** In the basis $(1,i)$ the columns of multiplication by $\alpha$ are $(1,1)^t$ and $(-1,1)^t$. The required generator is therefore $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$ modulo three.
