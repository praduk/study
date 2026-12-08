Let $C=C_G(a)$, the subgroup of elements of $G$ that commute with $a$. Then $C_H(a)=H\cap C$. By @[orbit–stabilizer for conjugation]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size, the $G$-class has size $m=[G:C]$, and the $H$-class has size $n=[H:H\cap C]$.

Since $H\trianglelefteq G$, the **diamond isomorphism theorem** gives

$$
C/(H\cap C)\cong HC/H\le G/H.
$$

Now $G/H$ has prime order $p$, so its subgroup $HC/H$ has order either $1$ or $p$. Thus $[C:H\cap C]$ is either $1$ or $p$.

Use @[multiplication of indices]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower to compute $[G:H\cap C]$ along the two sides of the diamond:

$$
\underbrace{[G:H][H:H\cap C]}_{p\,n}=\underbrace{[G:C][C:H\cap C]}_{m\,[C:H\cap C]}.
$$

- If $C\subseteq H$, then $H\cap C=C$, so $pn=m$ and $n=m/p$.
- If $C\not\subseteq H$, then $HC/H$ is nontrivial and has order $p$, so $pn=mp$ and $n=m$.

Hence the conjugacy class of $a$ in $H$ has size either $m$ or $m/p$. If $m$ is infinite, the same index identity gives $n=m$, since multiplying an infinite cardinal by a positive finite integer preserves its cardinality.
