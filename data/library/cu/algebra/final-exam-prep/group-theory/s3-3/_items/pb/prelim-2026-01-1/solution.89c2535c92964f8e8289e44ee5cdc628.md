### (a) What maximality says about the quotient

Because $H$ is normal, we can form the group $Q=G/H$. By @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso, a subgroup of $Q$ lifts to a subgroup of $G$ containing $H$. Maximality allows only $H$ and $G$ themselves, so the only subgroups of $Q$ are $\{1\}$ and $Q$. Since $H\ne G$, choose $a\ne1$ in $Q$. The subgroup $\langle a\rangle$ is nontrivial, so it must equal $Q$.

If $a$ had infinite order, $\langle a^2\rangle$ would be nontrivial and proper because it contains $a^2$ but misses every odd power. If $a$ had composite order $uv$ with $u,v>1$, then $a^u$ would have order $v$ by the @[order-of-a-power formula]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders. It too would generate a nontrivial proper subgroup. Both cases contradict maximality. Thus $Q$ has finite prime order, and this order is $[G:H]$ because its elements are the cosets of $H$.

### (b) List and count the maximal subgroups

Write $r$ for a rotation of order $p$ and $s$ for a reflection. The @[dihedral normal form]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form lists the elements as $r^i$ and $r^is$ for $0\le i<p$. Every nonidentity rotation generates $\langle r\rangle$ because $p$ is prime. Each reflection has order two, since $(r^is)^2=r^ir^{-i}=1$.

By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, a nontrivial proper subgroup has order $2$ or $p$. A subgroup of order $p$ contains no reflection and therefore equals the rotation subgroup. A subgroup of order $2$ has only one nonidentity member, which must be a reflection. Thus the candidates are

$$
\langle r\rangle,\qquad \langle r^is\rangle=\{1,r^is\}\quad(0\le i<p).
$$

The rotation subgroup has index $2$, and each reflection subgroup has index $p$. Both indices are prime, so the @[index multiplication formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower excludes an intermediate subgroup. The trivial subgroup lies properly inside $\langle r\rangle$, hence is not maximal. Distinct reflections give distinct two-element subgroups, so the total is $\boxed{p+1}$.
