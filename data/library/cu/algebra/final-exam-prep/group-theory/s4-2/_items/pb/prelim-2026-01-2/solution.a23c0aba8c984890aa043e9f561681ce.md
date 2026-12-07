### (a) Carry a stabilizer from one point to another

Fix $x,y$ and choose $g\in G$ with $gx=y$, using @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. If $h\in G_x$, then $(ghg^{-1})y=ghx=gx=y$. This proves $gG_xg^{-1}\subseteq G_y$. Conversely, if $k\in G_y$, then $(g^{-1}kg)x=g^{-1}ky=g^{-1}y=x$. Thus $g^{-1}kg\in G_x$ and $k\in gG_xg^{-1}$. Both inclusions prove $G_y=gG_xg^{-1}$.

### (b) Why an abelian transitive permutation group has order $n$

If $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group, conjugation changes no element, so (a) gives $G_y=G_x$ for all $y$. Now any element of $G_x$ belongs to every @[point stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, hence fixes all $n$ points. Since $G$ is literally a subgroup of $S_n$, its only such permutation is the identity. Therefore $G_x=\{1\}$. Its @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit has all $n$ points by transitivity, so @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|G|=n\cdot1=n$.

### (c) A noncyclic example on four points

Label four letters by the vectors of $\F_2^2$. For each $a\in\F_2^2$ take the translation $T_a(x)=x+a$. These form an abelian subgroup of $S_4$, since $T_aT_b=T_{a+b}=T_bT_a$, the identity is $T_0$, and each translation is its own inverse. There are four different translations, distinguished by their values at $0$.

The action is transitive because $T_{y-x}$ sends $x$ to $y$. For every nonzero $a$ we have $T_a^2=T_{2a}=T_0$, so all three nonidentity elements have order two. None can generate a @[group of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order four. Thus this transitive abelian group is not @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic.
