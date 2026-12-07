### The complement already gives every conjugate of $a$

Fix $a\in A$. The @[semidirect product decomposition]cu:algebra:final-exam-prep:group-theory:s5-5:th:split means every $g\in G$ has the form $g=bh$ with $b\in A$ and $h\in H$. Its conjugate of $a$ is

$$
gag^{-1}=b(hah^{-1})b^{-1}.
$$

Since $A$ is normal, $hah^{-1}$ lies in $A$. Since $A$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group, $b$ commutes with this element, so the right side reduces to $hah^{-1}$. Thus every $G$-conjugate is an $H$-conjugate. Conversely $H\le G$, so every $H$-conjugate occurs in the full class. Hence the @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy is exactly the @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit of $a$ @[under conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation by $H$.

### Count which elements of $H$ give the same conjugate

Starting with $h_1 a h_1^{-1}=h_2 a h_2^{-1}$, multiply both sides on the left by $h_2^{-1}$ and on the right by $h_1$. The result is $(h_2^{-1}h_1)a=a(h_2^{-1}h_1)$. Both multiplications are reversible, so giving the same conjugate is equivalent to $h_2^{-1}h_1$ commuting with $a$. This says $h_2^{-1}h_1$ lies in the @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal $C_H(a)$, or equivalently $h_1C_H(a)=h_2C_H(a)$. Thus the elements of the conjugacy class correspond one-to-one to the @[left cosets]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets of $C_H(a)$ in $H$. By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits,

$$
|\operatorname{Cl}_G(a)|=[H:C_H(a)]=\frac{|H|}{|C_H(a)|}.
$$
