### Express the class size as an index

For $x\in G$, its @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal $C_G(x)$ consists of the elements that commute with $x$. Equivalently it is the @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer of $x$ for the conjugation action. The @[class-size formula]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size therefore gives

$$
|\operatorname{Cl}_G(x)|=[G:C_G(x)].
$$

If $x\in Z(G)$, every conjugation fixes it. Its class has size $1$, which is at most $n/2$ because the integer $n$ is greater than $1$.

### A noncentral element enlarges its centralizer beyond the center

Let $x\notin Z(G)$. Every central element commutes with $x$, so $Z(G)\le C_G(x)$. Also $x$ commutes with itself. Hence $C_G(x)$ contains both the coset $Z(G)$ and the distinct coset $xZ(G)$, giving $[C_G(x):Z(G)]\ge2$. By the @[index multiplication formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower,

$$
n=[G:Z(G)]=[G:C_G(x)]\,[C_G(x):Z(G)].
$$

Dividing by the positive integer $[C_G(x):Z(G)]$ gives $[G:C_G(x)]=n/[C_G(x):Z(G)]\le n/2$, since this denominator is at least two. Together with the central case, this proves the desired bound on every class. The indices in this calculation are finite because $[G:Z(G)]=n$, even if the group itself is infinite.
