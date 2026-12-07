### (a) Recover $A_6$ as the kernel of the unique nontrivial homomorphism to $\{1,-1\}$

The @[sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map $\sgn:S_6\to\{1,-1\}$ sends every @[transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation to $-1$ and has kernel $A_6$. To see why an automorphism preserves this kernel, consider any nontrivial @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms $f:S_6\to\{1,-1\}$. For any $\sigma,t\in S_6$, commutativity of the target gives

$$
f(\sigma t\sigma^{-1})=f(\sigma)f(t)f(\sigma)^{-1}=f(t).
$$

All transpositions are @[conjugate]cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes, since relabeling the two swapped letters carries one transposition to any other. Thus $f$ takes one common value on all of them. If that value were $1$, then $f$ would be trivial because @[transpositions generate the symmetric group]cu:algebra:final-exam-prep:group-theory:s3-5:th:transposition-factorization. It follows that $f$ agrees with sign on a @[generating set]cu:algebra:final-exam-prep:group-theory:s2-4:df:generation, hence everywhere.

For an automorphism $\phi$, the map $\sgn\circ\phi$ is nontrivial since $\phi$ is onto and odd permutations exist. The uniqueness just proved gives $\sgn(\phi(g))=\sgn(g)$ for every $g$. Thus $g\in A_6$ exactly when $\phi(g)\in A_6$. This gives $\phi(A_6)\subseteq A_6$. For the reverse inclusion, take $h\in A_6$ and choose $g$ with $\phi(g)=h$ by surjectivity. Since $\phi(g)$ is even, the equivalence says $g\in A_6$, so $h\in\phi(A_6)$.

### (b) Use both the order and the sign of the image

Let $t$ be a transposition. We have $\phi(t)^2=\phi(t^2)=1$ and $\phi(t)\ne1$ by injectivity, so $\phi(t)$ has order two. Its @[disjoint cycle lengths]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order must all divide two. Apart from @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set, it is therefore a product of $k$ disjoint transpositions.

Part (a) gives $\sgn(\phi(t))=\sgn(t)=-1$. On the other hand $k$ transpositions have sign $(-1)^k$, so $k$ is odd. Each disjoint transposition uses two of the six letters, giving $k\le3$. Thus $k=1$ or $k=3$, exactly the two @[cycle types]cu:algebra:final-exam-prep:group-theory:s4-3:df:cycle-type in the question.
