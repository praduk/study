### (a) Fix the first coordinate in a transitive action

Choose $x_0\in X$. Given $(x,y)$, @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action supplies some $g$ with $gx=x_0$. Then $g(x,y)=(x_0,gy)$. Thus every @[diagonal orbit]cu:algebra:final-exam-prep:group-theory:s4-1:df:action-language contains at least one pair whose first coordinate is $x_0$.

To show uniqueness, suppose $g(x_0,y)=(x_0,y')$. This requires $gx_0=x_0$. Write $y=h x_0$, possible again by transitivity. Since $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group,

$$
y'=gy=g(hx_0)=h(gx_0)=hx_0=y.
$$

There are $|X|$ pairs of the form $(x_0,y)$, one for each $y\in X$. Existence shows that their orbits cover $X\times X$, and uniqueness shows that two distinct such pairs are never in the same orbit. There are **exactly $|X|$ @[orbits]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit** in the transitive case.

### (b) Apply the count separately inside each orbit

For an arbitrary action, choose one representative $x_i$ from each of the @[orbits]cu:algebra:final-exam-prep:group-theory:s4-1:th:orbit-partition. Then $X$ is the disjoint union of the sets $O_i=\Orb_G(x_i)$. Each action on $O_i$ is transitive. Moreover $O_i\times O_i$ is invariant under $G$, because both coordinates stay in $O_i$. By (a) this square contains exactly $|O_i|$ diagonal orbits. Squares belonging to different $i$ are disjoint, so their orbits are distinct.

These squares alone contribute $\sum_i |O_i|=|X|$ orbits. Pairs whose two coordinates lie in different $O_i$ can only increase the total. If $X$ is empty, both $X\times X$ and its set of orbits are empty, so the bound holds there as well.
