### Arrange the roots in a nested sequence

For $m\ge0$, let $U_m=\{z\in\C:z^{p^m}=1\}$. The @[description of complex roots of unity]cu:algebra:final-exam-prep:group-theory:s1-1:df:roots-of-unity gives

$$
U_m=\langle e^{2\pi i/p^m}\rangle,\qquad |U_m|=p^m.
$$

If $z^{p^m}=1$, raising both sides to the $p$th power gives $z^{p^{m+1}}=1$. Thus $U_0=\{1\}\subseteq U_1\subseteq U_2\subseteq\cdots$, and by definition $G_p$ is their union.

### An infinite subgroup contains every level

Let $H\le G_p$ be infinite, and fix any $n\ge0$. Since $U_n$ is finite, we can choose $h\in H$ outside $U_n$. Let $m$ be the least integer with $h\in U_m$. If $m\le n$, the nesting would put $h\in U_m\subseteq U_n$, contrary to the choice of $h$. Thus $m>n$. The @[criterion for powers equal to the identity]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents shows that the order of $h$ @[divides]cu:algebra:final-exam-prep:df:divides $p^m$ since $h^{p^m}=1$. Every @[proper positive divisor]cu:algebra:final-exam-prep:df:divides of $p^m$ divides $p^{m-1}$, whereas $h^{p^{m-1}}\ne1$ by minimality. Hence $h$ has order exactly $p^m$.

Now $\langle h\rangle$ is a @[subgroup]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup of $U_m$ with as many elements as $U_m$, so they are equal. Because $h\in H$, all its powers belong to $H$. We have proved

$$
U_n\subseteq U_m=\langle h\rangle\subseteq H.
$$

This works for every $n$. Taking the union gives $G_p\subseteq H$, so $H=G_p$. Consequently **every proper subgroup of $G_p$ is finite**.
