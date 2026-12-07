### (a) Split a triangular matrix into its two factors

Write $T,D,U$ for the groups in the question. For $t\in T$ let $\pi(t)$ be the @[diagonal matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes with the same diagonal entries as $t$. The $i$th diagonal entry of a product of upper triangular matrices is $t_{ii}s_{ii}$. In the sum $\sum_jt_{ij}s_{ji}$ all terms with $j<i$ or $j>i$ vanish by triangularity. Thus $\pi:T\to D$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms. Its restriction to $D$ is the identity, so it is onto.

Its kernel is $U$, hence $U$ is normal. If $d=\pi(t)$, then $\pi(td^{-1})=1$, so $t=(td^{-1})d$ is a product of a member of $U$ and a member of $D$. Also $U\cap D=\{I\}$ because a diagonal matrix with every diagonal entry one is $I$. These are the hypotheses of the @[internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split, giving $T=U\rtimes D$ with $D$ acting by conjugation.

### (b) Separate the characteristic prime from the other primes

Write $|F|=p^f$ by the @[finite field order theorem]cu:algebra:final-exam-prep:group-theory:s1-4:th:finite-field-order. Row $i$ has $n-i$ entries strictly above the diagonal. Adding over all rows gives $(n-1)+(n-2)+\cdots+0=n(n-1)/2$ independent entries in $U$. In $D$ each of the $n$ diagonal entries must be nonzero. Thus

$$
|U|=(p^f)^{n(n-1)/2},\qquad |D|=(p^f-1)^n,\qquad |T|=|U||D|.
$$

The first order is a power of $p$ and the second is coprime to $p$. If $p$ divides $|T|$, then $U$ has the full Sylow $p$-order. It is normal by (a), giving exactly one Sylow $p$-subgroup, with $1=p^0$.

Let $q\ne p$ divide $|T|$. All the factors of $q$ occur in $|D|$, so a Sylow $q$-subgroup $Q$ of $D$ is also Sylow in $T$. All diagonal matrices commute, hence every element of $D$ fixes every element of $Q$ by conjugation. In particular $D\le N_T(Q)$. By the @[Sylow index formula]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow the desired number is $[T:N_T(Q)]$. The @[index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange gives

$$
[T:D]=[T:N_T(Q)]\,[N_T(Q):D].
$$

The left side equals $|U|$, a power of $p$, so its positive divisor $[T:N_T(Q)]$ is also a power of $p$.
