### What the two cyclic subgroups have in common

Let $x,y$ have order six, and put $A=\langle x\rangle$ and $B=\langle y\rangle$. If $A=B$, then $x$ and $y$ are powers of the same element and @[commute]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. Assume now $A\ne B$. Both have @[index two]cu:algebra:final-exam-prep:group-theory:s3-2:df:index in $G$, so both are @[normal]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two. Consequently $AB$ is a @[subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products. It contains $A$ and an element of $B$ outside $A$. A @[subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup properly containing $A$ has order divisible by six and greater than six, so it must be all of $G$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

Write $C=A\cap B$. The @[product-size formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size gives

$$
|C|=\frac{|A||B|}{|AB|}=\frac{6\cdot6}{12}=3.
$$

Every $c\in C$ commutes with all of $A$ because $A$ is cyclic, and likewise with all of $B$. Since every $g\in G$ is a product $ab$, it follows that $c(ab)=(ab)c$. Thus $C$ lies in the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center of $G$.

### Why the remaining factor is abelian

By @[Sylow existence]cu:algebra:final-exam-prep:group-theory:s3-2:th:sylow-existence, $G$ has a subgroup $P$ of order four. If $P$ contains an element of order four, it is cyclic. Otherwise all its nonidentity elements have @[order two]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order by Lagrange. Every member of $P$ is therefore equal to its own inverse, including the product $uv$. Thus for $u,v\in P$,

$$
uv=(uv)^{-1}=v^{-1}u^{-1}=vu.
$$

In either case $P$ is abelian.

The order of $P\cap C$ @[divides]cu:algebra:final-exam-prep:df:divides both four and three, so $P\cap C=\{1\}$. The same product-size formula now gives $|PC|=4\cdot3=12$, hence $PC=G$. Any two elements of $G$ have the forms $uc$ and $vd$ with $u,v\in P$ and $c,d\in C$. The central factors commute with everything, and $u,v$ commute with one another. Thus $(uc)(vd)=uvcd=vudc=(vd)(uc)$. In particular $xy=yx$.
