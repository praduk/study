### (a) Factor the three moduli over $\F_3$

Squaring $0,1,-1$ gives $0,1,1$. Thus no square equals $-1=2$. The first @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $x^2+1$ cannot vanish, and neither can the third, since $x^2+2x+2=(x+1)^2+1$. By the @[quadratic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small both are @[irreducible]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element. Their @[quotient rings are fields]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient, each of size nine: the @[unique remainders]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form are $a+bx$ with three choices for each coefficient. Each is a product consisting of just one @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field.

The middle polynomial is $x^2+2=x^2-1=(x-1)(x+1)$. The two factors are @[comaximal]cu:algebra:final-exam-prep:ring-theory:s7-6:df:comaximal-products since their difference is the nonzero constant $2$, a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit in $\F_3$. The @[Chinese remainder theorem]cu:algebra:final-exam-prep:ring-theory:s7-6:th:crt identifies the quotient with $\F_3\times\F_3$ by

$$
[h]\longmapsto \bigl(h(1),h(-1)\bigr).
$$

Indeed, the two coordinates record the remainders modulo the two @[linear factors]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree.

### (b) Write down the isomorphism between the first and third rings

Let $u$ be the class of $x$ in the first @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms and $v$ its class in the third. In the third ring, $(v+1)^2+1=v^2+2v+2=0$. Thus $v+1$ satisfies the relation defining $u$. @[Evaluation]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism defines a homomorphism from the first ring to the third, explicitly

$$
a+bu\longmapsto a+b(v+1).
$$

It is well defined because every multiple of $x^2+1$ vanishes at $v+1$. Its inverse sends $v$ to $u-1$: substituting $u-1$ into $(x+1)^2+1$ gives $u^2+1=0$. The composite on the first ring sends $u\mapsto v+1\mapsto (u-1)+1=u$. The other sends $v\mapsto u-1\mapsto (v+1)-1=v$. Each composite also fixes the scalars, hence fixes every element, since every element is linear in its generator.

There are no further @[isomorphic]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ring-isomorphism pairs. In the middle ring the nonzero elements $(1,0)$ and $(0,1)$ have product zero. Neither field has such elements, and an isomorphism would preserve this product.
