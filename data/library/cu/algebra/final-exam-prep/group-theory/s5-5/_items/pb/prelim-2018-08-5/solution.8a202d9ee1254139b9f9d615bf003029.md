### Determine the possible conjugation actions

Choose generators $a$ of the normal copy of $C_{p^2}$ and $b$ of the acting copy. By the @[definition of a semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, we must choose a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms from $\langle b\rangle$ to $\Aut(\langle a\rangle)$. By @[automorphisms of a cyclic group]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut, the image of $b$ has the form $a\mapsto a^u$ for a unit $u$ modulo $p^2$. Conjugating $j$ times sends $a$ to $a^{u^j}$. Consequently the relation $b^{p^2}=1$ holds for this action exactly when

$$
u^{p^2}\equiv1\pmod{p^2}.
$$

Reduce modulo $p$. The residue of $u$ in $\F_p^\times$ now has order dividing $p^2$ and dividing $|\F_p^\times|=p-1$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. These integers are coprime, so $u\equiv1\pmod p$. Write $u=1+kp$ modulo $p^2$, where $0\le k<p$. Conversely $(1+jkp)(1+kp)=1+(j+1)kp+jk^2p^2$. The last term vanishes modulo $p^2$. Starting at $j=0$, @[induction]cu:algebra:final-exam-prep:th:induction gives $(1+kp)^j\equiv1+jkp\pmod{p^2}$ for every $j\ge0$. In particular $j=p$ gives one, so every listed $u$ defines a valid action.

### Compare the resulting products

If $k=0$, the acting generator fixes $a$. Thus the action is trivial and the group is $C_{p^2}\times C_{p^2}$.

If $k\ne0$, choose $1\le j<p$ such that $jk\equiv1\pmod p$. Since $j$ is coprime to $p^2$, $b^j$ is another @[generator of the acting group]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders. Its exponent multiplier is

$$
u^j\equiv 1+jkp\equiv 1+p\pmod{p^2}.
$$

Thus, in suitable generators, **every** nontrivial action is $bab^{-1}=a^{1+p}$. This determines the multiplication explicitly. Every element is uniquely $a^i b^m$ with exponents read modulo $p^2$. Since conjugating by $b^m$ multiplies the exponent of $a$ by $(1+p)^m$, the product is

$$
\begin{aligned}
(a^i b^m)(a^j b^n)&=a^i(b^m a^j b^{-m})b^{m+n}\\
&=a^{\,i+(1+p)^m j}b^{m+n}.
\end{aligned}
$$

Consequently matching the two generators in any two products with this normalized action preserves multiplication and bijects the elements. The action occurs by the construction above and is nontrivial since $a^p\ne1$. Its group is therefore @[nonabelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. We get exactly two @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism types, the @[direct product]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product and this one nonabelian semidirect product.
