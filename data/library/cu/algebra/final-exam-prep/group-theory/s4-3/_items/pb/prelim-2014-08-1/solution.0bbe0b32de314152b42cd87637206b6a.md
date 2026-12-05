**Strategy.** Compare the centralizers of the same element in the group and subgroup. Their class sizes differ by the index of a subgroup containing the prime-index subgroup.

1. **Express both class sizes.** Put $C=C_G(a)$, so $C_H(a)=C\cap H$ (@[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal). The $G$-class has size $[G:C]$ and the $H$-class has size $[H:H\cap C]$ by @[the class-size formula]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size.

2. **Introduce the intermediate subgroup.** Since $H$ is normal, $HC$ is a subgroup and $[HC:C]=[H:H\cap C]$ by the bijection $h(H\cap C)\mapsto hC$ (@[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size). Therefore $m=[G:HC]\,[H:H\cap C]$.

3. **Use the prime index.** @[The intermediate index]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower $[G:HC]$ divides $[G:H]=p$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange and is $1$ or $p$, as required.
