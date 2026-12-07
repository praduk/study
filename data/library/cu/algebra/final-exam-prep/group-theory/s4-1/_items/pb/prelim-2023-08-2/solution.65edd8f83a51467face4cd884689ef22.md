### How many pairs can be reached from $(y,z)$?

The product action is given by $g(y,z)=(gy,gz)$, so the same element must move both coordinates. Hence $g$ fixes $(y,z)$ precisely when $gy=y$ and $gz=z$. By the @[definition of a stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, $\Stab_G((y,z))=\Stab_G(y)\cap \Stab_G(z)$. The @[orbit–stabilizer theorem]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits now gives the number of reachable pairs as

$$
|\Orb_G((y,z))|=[G:\Stab_G(y)\cap \Stab_G(z)].
$$

### Compare with the number of all pairs

Each given action is transitive, so $\Orb_G(y)=Y$ and $\Orb_G(z)=Z$. Applying the same theorem separately gives $|Y|=[G:\Stab_G(y)]$ and $|Z|=[G:\Stab_G(z)]$. Consequently there are $[G:\Stab_G(y)][G:\Stab_G(z)]$ possible @[ordered pairs]cu:algebra:final-exam-prep:df:products-and-relations altogether.

If the product action is transitive, every pair is reachable from $(y,z)$, so these counts agree. Conversely, if they agree, the @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit $\Orb_G((y,z))$ is a subset of $Y\times Z$ of the same finite size. It must be the whole product, which is exactly @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. Finiteness matters in this converse: $g\mapsto gy$ is onto $Y$ and $g\mapsto gz$ is onto $Z$, so each factor has at most $|G|$ elements. A proper subset of their finite product would have strictly smaller size.
