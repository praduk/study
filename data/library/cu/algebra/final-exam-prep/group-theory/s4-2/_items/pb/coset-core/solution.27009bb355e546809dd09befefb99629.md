**Strategy.** Compute the kernel by asking which elements fix every coset. In the order-ten example, the kernel has only two candidates.

1. **Test when a coset is fixed.** (a) Left multiplication gives a homomorphism $\rho:G\to\Sym(X)$. An element fixes $xH$ precisely when $x^{-1}gx\in H$.

2. **Identify the kernel and image.** Thus $N=\ker\rho=\bigcap_{x\in G}xHx^{-1}$, a normal subgroup contained in $H$ (take $x=1$). The first isomorphism theorem gives $G/N\cong\rho(G)$. See @cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action and @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso.

3. **Apply the result to five cosets.** (b) Apply (a) to the given $H$. There are $10/2=5$ cosets by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. The only subgroups of $H$ are $1$ and $H$. The kernel cannot equal the nonnormal $H$, so the homomorphism to $S_5$ is injective.
