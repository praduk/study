**Strategy.** Multiply a nonzero ideal element by a nonunit and use cancellation to prove the new principal ideal is strictly smaller.

**Construct the subideal.** Choose $0\ne a\in I$ and a nonzero nonunit $c\in R$, possible because the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings is not a field. Then $(ca)\subseteq I$ by the @[ideal laws]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, and $ca\ne0$.

**Prove strict containment.** If $a\in(ca)$ then $a=rca$ for some $r\in R$. Cancelling $a$ by @[domain cancellation]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite gives $1=rc$, making $c$ a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit, a contradiction.

Thus $a$ witnesses the proper containment $(ca)\subsetneq I$, including when $I=R$.

**Definitions and results used** · @[Principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal
