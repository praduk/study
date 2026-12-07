### Every automorphism induces an automorphism of $G/Z(G)$

Write $Z=Z(G)$. For $\alpha\in\Aut(G)$ and $z\in Z$, the equality $zx=xz$ gives $\alpha(z)\alpha(x)=\alpha(x)\alpha(z)$ for all $x$. As $\alpha$ is onto, $\alpha(z)$ commutes with every element of $G$, so $\alpha(Z)\subseteq Z$. Applying the same argument to $\alpha^{-1}$ gives $\alpha^{-1}(Z)\subseteq Z$. Applying $\alpha$ to this inclusion yields $Z\subseteq\alpha(Z)$. This proves the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center is @[characteristic]cu:algebra:final-exam-prep:group-theory:s4-4:df:characteristic-subgroup.

Define $\bar\alpha(xZ)=\alpha(x)Z$. To check this is independent of the representative, suppose $x'=xz$ with $z\in Z$. Then $\alpha(x')=\alpha(x)\alpha(z)$ with $\alpha(z)\in Z$, giving the same coset. Multiplication of cosets is respected because $\alpha$ preserves products, and the map induced by $\alpha^{-1}$ is an inverse. Hence $\bar\alpha$ is indeed an automorphism of the quotient.

### Recognize the central automorphisms as a kernel

Set $\Phi(\alpha)=\bar\alpha$. For any two automorphisms, both $\Phi(\alpha\circ\beta)$ and $\bar\alpha\circ\bar\beta$ send $xZ$ to $\alpha(\beta(x))Z$. Thus $\Phi:\Aut(G)\to\Aut(G/Z)$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms.

An automorphism $\alpha$ belongs to $\ker\Phi$ precisely when its induced map fixes every coset. For each $x$, the @[coset equality test]cu:algebra:final-exam-prep:group-theory:s3-1:th:coset-equality gives

$$
\bar\alpha(xZ)=xZ
\iff\alpha(x)Z=xZ
\iff x^{-1}\alpha(x)\in Z.
$$

Requiring this for every $x$ is exactly the definition of a central automorphism in the question. Thus $N=\ker\Phi$. Since @[every kernel is a normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:th:normal-criteria, $N\trianglelefteq\Aut(G)$.
