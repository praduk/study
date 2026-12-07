### What simplicity would imply for the smaller action

Suppose for contradiction that $G$ is @[simple]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series, and write $m=|X|$. The action on $X$ defines a @[permutation homomorphism]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation $\rho:G\to S_X$. Since $X$ has at least two points, @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action supplies an element taking one to the other. Its image under $\rho$ moves a point, so the image of $\rho$ is nontrivial. The kernel is normal as for every homomorphism, and the moving element lies outside it. Thus $\ker\rho$ is a proper normal subgroup of $G$. Simplicity forces $\ker\rho=\{1\}$.

It follows that $\rho$ identifies $G$ with a subgroup of $S_X$. In particular $G$ is finite, even though the question did not assume this. Since $|S_X|=m!$, @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange gives $|G|\mid m!$.

### What the larger action forces to divide $|G|$

Choose $y\in Y$. Transitivity gives $\Orb_G(y)=Y$, so @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits yields

$$
|G|=|\Orb_G(y)|\,|\Stab_G(y)|=p\,|\Stab_G(y)|.
$$

Now $p$ divides $|G|$ and $|G|$ divides $m!$, so $p$ divides $m!$. But every factor of $m!=1\cdot2\cdots m$ is smaller than $p$, and a prime dividing a product must divide a factor. This contradiction proves that $G$ is not simple.
