Let $H$ be a subgroup of smallest index $p$ in $G$.  Let $G$ act on $G/H$ by left multiplication.  This induces a homomrphism
$$
\phi: G\to S_{G/H} \isoto S_p.
$$
Let $K=\ker \phi$.  We have

$$
\aligned{
[G:K] &= [G:H][H:K] \\
[G:K] &= p[H:K] \\
}
$$

By the first isomorphism theorem, $G/K$ @[embeds]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms in $S_p$, so $p[H:K]=[G:K]$ divides $p!$. Every prime dividing $[H:K]$ must divide $(p-1)!$.  But it must also divide $|G|$, because
$$
|G| = [G:H][H:K]|K|.
$$
This is impossible for any prime greater than 1 because $p$ is the smallest prime dividing $|G|$. So $[H:K]=1$.  Thus $H=K$.

**Sources** · @[Lagrange’s theorem and the index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange · @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso.
