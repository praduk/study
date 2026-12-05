**Strategy.** View the ratio as a group homomorphism and count its image from its kernel. Telescope its norm and compare subgroup orders.

1. **Identify the image and kernel.** **(iii)** On the multiplicative group $H=\F_{q^m}^{\times}$ define $d(\alpha)=\alpha/\sigma(\alpha)$. Since $H$ is abelian and $\sigma$ is an @[automorphism]cu:algebra:final-exam-prep:group-theory:s4-4:df:automorphisms, $d(\alpha\beta)=d(\alpha)d(\beta)$. Its image is $S$. Its kernel consists exactly of the fixed elements $\sigma(\alpha)=\alpha$, which are the $q-1$ nonzero scalars by the supplied identification.

2. **Count the image.** The @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives

   $$
   |S|=\frac{q^m-1}{q-1}=1+q+\cdots+q^{m-1}.
   $$

3. **Telescope the norm.** **(iv)** For each $\alpha\in H$ the factors in the norm of $d(\alpha)$ cancel successively:

   $$
   N(d(\alpha))=\prod_{j=0}^{m-1}\frac{\sigma^j(\alpha)}{\sigma^{j+1}(\alpha)}
   =\frac{\alpha}{\sigma^m(\alpha)}=1.
   $$

   Hence $S\subseteq\ker N$.

4. **Compare the orders.** Since the norm is onto a group of size $q-1$, the @[same counting theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives $|\ker N|=(q^m-1)/(q-1)=|S|$. The containment is an equality of finite subgroups. For $m=1$ both groups in the equality are trivial.
