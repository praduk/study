### Construct a nonzero ideal inside the given ideal

Let $I$ be any nonzero ideal and choose $0\ne a\in I$. Because $R$ is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings that is not a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field, there is a nonzero element $c$ that is not a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit. Multiply $a$ by $c$ and take the @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $J=(ca)$. Every member of $J$ has the form $r(ca)=(rc)a$. These elements belong to $I$ by @[ideal absorption]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, so $J\subseteq I$. Furthermore $ca\ne0$ because both factors are nonzero in a domain. Thus $J$ is nonzero.

### Exhibit an element of $I$ outside the smaller ideal

The element $a$ itself does the job. If $a\in J$, there would be an $r\in R$ with $a=rca$. Equivalently $(1-rc)a=0$. Since $a\ne0$, @[cancellation in a domain]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite gives $rc=1$. This would make $c$ invertible, contradicting its choice. We have shown $a\in I\setminus J$, so $0\subsetneq J\subsetneq I$ as required.
