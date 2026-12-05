Let $H\le G$ have index $p$. Left multiplication on the $p$ left cosets defines a homomorphism $\varphi:G\to S_p$. Let $K=\ker\varphi$. An element of $K$ fixes the coset $H$, so it belongs to $H$; hence $K\le H$.

By the First Isomorphism Theorem the image has order $[G:K]$, which is a power of $p$ because $|G|=p^a$. It divides $p!$ because it is a subgroup of $S_p$. There is only one factor divisible by $p$ in the list $1,2,\ldots,p$, so the highest power of $p$ dividing $p!$ is $p$ itself. Thus $[G:K]\le p$. But

$$
[G:K]=[G:H][H:K]=p[H:K]\ge p.
$$

Therefore $[H:K]=1$, so $H=K$. A kernel is normal, proving the claim.

If $|G|=p^2$, Cauchy's theorem supplies an element of order $p$. Its cyclic subgroup has order $p$ and index $p$, so it is normal by the first part.

**Sources** · @[the coset action and its kernel]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action · @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso · @[Lagrange’s theorem and the index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange · @[Cauchy’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:cauchy.
