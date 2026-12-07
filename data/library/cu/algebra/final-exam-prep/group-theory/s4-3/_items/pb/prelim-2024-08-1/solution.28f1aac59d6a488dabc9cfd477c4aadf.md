### (a) Separate the singleton classes in the class equation

Write $|G|=p^a$ with $a\ge1$. A @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy is a singleton exactly when every $g\in G$ fixes its member $x$ @[under conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation, that is, when $gx=xg$ for all $g$. Thus the singleton classes together account for precisely the elements of $Z(G)$.

For any other class, the @[class-size formula]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size gives its size as $[G:C_G(x)]$. This index divides $p^a$, and it is greater than $1$ because $x$ is noncentral. Hence it is a positive multiple of $p$. Choose one representative $x_i$ from each nonsingleton class. The @[class equation]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-eqn now reads

$$
p^a=|Z(G)|+\sum_i[G:C_G(x_i)].
$$

The left side and every summand after $|Z(G)|$ are divisible by $p$. Subtracting those summands shows that $p\mid |Z(G)|$. Since the identity belongs to the @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center, its size is positive, hence at least $p$.

### (b) Exclude the two larger center sizes

Now $|G|=p^3$ and $G$ is @[nonabelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. By (a) and @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, the only possible center sizes are $p,p^2,p^3$. Size $p^3$ would give $Z(G)=G$, making $G$ abelian.

Suppose $|Z(G)|=p^2$. Then $G/Z(G)$ has order $p$, so it is @[cyclic]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. Choose a generating coset $aZ(G)$. For every $g\in G$, its coset is $(aZ(G))^i=a^iZ(G)$ for some $i$, so $g=a^iz$ for a central element $z$. For any two such elements,

$$
(a^i z)(a^j w)=a^{i+j}zw=a^{j+i}wz=(a^j w)(a^i z).
$$

Thus a @[cyclic central quotient]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclic-central-quotient would again make $G$ abelian. Both larger possibilities are excluded, leaving $\boxed{|Z(G)|=p}$.
