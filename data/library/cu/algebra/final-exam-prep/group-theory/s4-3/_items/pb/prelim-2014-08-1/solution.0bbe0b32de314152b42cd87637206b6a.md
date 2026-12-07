### Compare the centralizers in $G$ and $H$

Write $C=C_G(a)$ for the group of elements commuting with $a$. Restricting to $H$ gives $C_H(a)=H\cap C$. By the @[conjugacy class-size formula]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size, the two class sizes are

$$
m=[G:C],\qquad |\operatorname{Cl}_H(a)|=[H:H\cap C].
$$

To compare them, insert the subgroup $HC$ between $C$ and $G$. It is a @[subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products because $H$ is normal.

Every coset of $C$ in $HC$ has a representative $h\in H$, since $(hc)C=hC$. Moreover $h_1C=h_2C$ exactly when $h_2^{-1}h_1\in C$, which for $h_1,h_2\in H$ means $h_2^{-1}h_1\in H\cap C$. Thus $h(H\cap C)\mapsto hC$ is a bijection, proving $[HC:C]=[H:H\cap C]$.

### Prime index leaves two possible factors

The @[index multiplication formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower applied to $C\le HC\le G$ gives

$$
m=[G:HC][HC:C]=[G:HC]\,|\operatorname{Cl}_H(a)|.
$$

Applied instead to $H\le HC\le G$, it gives $p=[G:HC][HC:H]$, so $[G:HC]$ is $1$ or $p$. For finite $m$, divide the first equality by $[G:HC]$. If $HC=G$, that denominator is $1$ and the $H$-class has size $m$. If $[G:HC]=p$, its size is $m/p$ (and $p$ necessarily divides $m$). For an infinite class the product identity still makes sense as cardinal multiplication. Its finite factor $[G:HC]$ is positive, so the $H$-class has the same infinite @[cardinality]cu:algebra:final-exam-prep:df:set-notation as the $G$-class.
