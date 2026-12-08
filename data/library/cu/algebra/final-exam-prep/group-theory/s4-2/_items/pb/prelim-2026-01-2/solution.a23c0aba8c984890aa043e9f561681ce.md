### (a) Carry a stabilizer from one point to another

Fix $x,y$ and choose $g\in G$ with $gx=y$, using @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. If $h\in \Stab_G(x)$, then $(ghg^{-1})y=ghx=gx=y$. This proves $g\Stab_G(x)g^{-1}\subseteq \Stab_G(y)$. Conversely, if $k\in \Stab_G(y)$, then $(g^{-1}kg)x=g^{-1}ky=g^{-1}y=x$. Thus $g^{-1}kg\in \Stab_G(x)$ and $k\in g\Stab_G(x)g^{-1}$. Both inclusions prove $\Stab_G(y)=g\Stab_G(x)g^{-1}$.

### (b) Why an abelian transitive permutation group has order $n$

If $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group, conjugation changes no element, so (a) gives $\Stab_G(y)=\Stab_G(x)$ for all $y$. Now any element of $\Stab_G(x)$ belongs to every @[point stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, hence fixes all $n$ points. Since $G$ is literally a subgroup of $S_n$, its only such permutation is the identity. Therefore $\Stab_G(x)=\{1\}$. The @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit $\Orb_G(x)$ has all $n$ points by transitivity, so @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|G|=n\cdot1=n$.

### (c) A noncyclic example on four points

The double transpositions $V_4\subseteq S_4$.
