**@[Linear maps]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map give automorphisms.** In @[the Fano plane]cu:algebra:final-exam-prep:group-theory:s6-2:df:fano, the point set is $V\setminus\{0\}$ for $V=\F_2^3$, and the third point on the line through $u\ne v$ is $u+v$. Every invertible linear map preserves these triples. It acts faithfully since fixing all nonzero vectors and zero fixes the map.

**Recover addition from incidence.** Conversely let an incidence automorphism act by $f$ on the points; lines are determined by their points. Set $f(0)=0$. For distinct nonzero $u,v$, preservation of the unique third point gives

$$
f(u+v)=f(u)+f(v).
$$

For $u=v$ both sides are zero in @[characteristic two]cu:algebra:final-exam-prep:group-theory:s1-4:df:field-characteristic, and when one argument is zero the identity holds by construction. Additivity is exactly $\F_2$-linearity because the only scalars are zero and one. The point permutation therefore extends to an invertible linear map.

**Count.** By @[the ordered-basis count]cu:algebra:final-exam-prep:group-theory:s1-4:th:ordered-bases its order is $(8-1)(8-2)(8-4)=168$. The factors choose the images of a basis, equivalently an ordered noncollinear triple of points.
