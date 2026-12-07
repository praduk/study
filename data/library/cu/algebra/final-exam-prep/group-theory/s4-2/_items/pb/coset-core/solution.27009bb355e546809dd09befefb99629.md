### (a) The kernel of the coset action

Let $X$ be the set of @[left cosets]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets. For each $g\in G$, define $\rho(g)(xH)=gxH$. Equal cosets remain equal after left multiplication. Also $\rho(g^{-1})$ reverses $\rho(g)$, and $\rho(g)\rho(h)=\rho(gh)$ since $g(hxH)=(gh)xH$. Thus $\rho:G\to\Sym(X)$ is the @[coset action homomorphism]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action.

The kernel consists of those $g$ fixing *every* coset. For a particular coset, the @[coset equality test]cu:algebra:final-exam-prep:group-theory:s3-1:th:coset-equality gives

$$
gxH=xH\iff x^{-1}gx\in H\iff g\in xHx^{-1}.
$$

Requiring this for all $x$ gives $N=\ker\rho=\bigcap_{x\in G}xHx^{-1}$. The intersection appears because a kernel element must fix every coset simultaneously. Taking $x=1$ shows $N\subseteq H$. As a kernel it is normal, and the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso identifies $G/N$ with the subgroup $\rho(G)$ of $\Sym(X)$.

### (b) Why the action on five cosets is faithful

Take the given nonnormal $H$ of order two. There are $10/2=5$ left cosets by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, so numbering them makes $\rho$ a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms to $S_5$. Its kernel $N$ is contained in $H$, which has just two subgroups, $\{1\}$ and $H$. But $N$ is normal in $G$, while $H$ is not, so $N=\{1\}$. If $\rho(a)=\rho(b)$, then $b^{-1}a\in N$ and hence $a=b$. This proves injectivity. Thus $G\cong\rho(G)\le S_5$.
