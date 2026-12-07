### Construct a proper ideal from a nonunit and the variable

The assertion is true. Choose a nonzero @[nonunit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit $a\in R$, which exists because $R$ is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings but is not a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. Consider the @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal $I=(a,x)$ in $R[x]$. By the @[definition of a generated ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max, its elements have the form $au(x)+xv(x)$. If $1$ belonged to $I$, setting $x=0$ in such an expression for $1$ would give $1=au(0)$ in $R$. This would give $a$ an inverse. Hence $I$ is proper.

### Show that no polynomial can generate this ideal

Suppose $I=(f)$. Because $a\in I$, there is a polynomial $g$ with $a=fg$. Both factors are nonzero. By @[degree additivity in a domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree,

$$
0=\deg(a)=\deg(f)+\deg(g).
$$

Both degrees are nonnegative, so $f$ is a nonzero constant, say $c\in R$. Now $x\in I$ as well, so $x=ch(x)$. Writing $h=h_0+h_1x+\cdots$, the coefficient of $x$ on the right is $ch_1$ because $c$ is constant. Comparing the coefficients of $x$ gives $1=c h_1$, where $h_1$ is the coefficient of $x$ in $h$. Thus $c$ is a unit. Its ideal would contain $1$, contradicting properness. We have exhibited an ideal of $R[x]$ that is not principal, which rules out a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh.
