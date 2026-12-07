### How many pairs can be reached from $(y,z)$?

The product action is given by $g(y,z)=(gy,gz)$, so the same element must move both coordinates. Hence $g$ fixes $(y,z)$ precisely when $gy=y$ and $gz=z$. By the @[definition of a stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, the pair stabilizer is $G_y\cap G_z$. The @[orbit–stabilizer theorem]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits now gives the number of reachable pairs as

$$
|G(y,z)|=[G:G_y\cap G_z].
$$

### Compare with the number of all pairs

Each given action is transitive, so $Gy=Y$ and $Gz=Z$. Applying the same theorem separately gives $|Y|=[G:G_y]$ and $|Z|=[G:G_z]$. Consequently there are $[G:G_y][G:G_z]$ possible @[ordered pairs]cu:algebra:final-exam-prep:df:products-and-relations altogether.

If the product action is transitive, every pair is reachable from $(y,z)$, so these counts agree. Conversely, if they agree, the @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit $G(y,z)$ is a subset of $Y\times Z$ of the same finite size. It must be the whole product, which is exactly @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. Finiteness here follows from the transitive actions of the finite group $G$ on both factors.
