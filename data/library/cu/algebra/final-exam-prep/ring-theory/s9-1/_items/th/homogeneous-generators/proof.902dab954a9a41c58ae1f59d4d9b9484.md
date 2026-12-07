**Construct generators.** If $I$ is homogeneous, let $H$ consist of all nonzero homogeneous components of all elements of $I$. Then $H\subseteq I$. Every $f\in I$ is the sum of its components, so $I=(H)$ by the @[definition of a generated ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max. For $I=(0)$ this allows the empty set of generators.

**Extract a component.** Conversely let $I=(H)$ with each nonzero $h\in H$ homogeneous of degree $e_h$. Any $f\in I$ is a finite sum $\sum_j g_j h_j$, omitting zero generators. For $d\ge0$,

$$
f_d=\sum_j (g_j)_{d-e_{h_j}}\,h_j,
$$

where components of negative degree mean zero. Indeed multiplication by a @[homogeneous polynomial]cu:algebra:final-exam-prep:ring-theory:s9-1:df:homogeneous-polynomial of degree $e$ increases the @[total degree]cu:algebra:final-exam-prep:ring-theory:s9-1:df:total-degree of each surviving @[monomial]cu:algebra:final-exam-prep:ring-theory:s9-1:df:monomial by $e$. Every displayed summand belongs to $I$, hence so does each @[component]cu:algebra:final-exam-prep:ring-theory:s9-1:df:homogeneous-component $f_d$.
