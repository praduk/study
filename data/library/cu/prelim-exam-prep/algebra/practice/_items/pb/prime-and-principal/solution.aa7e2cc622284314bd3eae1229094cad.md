### 1. An irreducible element in a UFD generates a prime ideal

#### Translate primality into a divisibility claim

Let $p$ be irreducible in the UFD $R$. Membership in the @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $(p)$ means exactly divisibility by $p$. The ideal is proper: if it contained $1$, then $1=pr$ would make $p$ a unit, whereas an irreducible is a nonunit. To show $(p)$ is a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, take $ab\in(p)$ and show that $p\mid a$ or $p\mid b$.

#### Locate the factor $p$ in a factorization of $ab$

If $a=0$ or $b=0$, that factor belongs to $(p)$ since $0=p\cdot0$. Otherwise $ab\ne0$ in the domain. Write $ab=pc$ with $c\ne0$. Factor $a,b,c$ into irreducibles, writing a unit as just its unit factor with no irreducibles. The expression $pc$ supplies a factorization of $ab$ that includes $p$. Multiplying the factorizations of $a$ and $b$ gives another factorization of the same element.

By @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, some factor in this second list is associated to $p$. That factor comes from $a$ or from $b$. Since an associate has the form $up$ with $u$ a unit, the corresponding element is divisible by $p$. Thus $a\in(p)$ or $b\in(p)$, exactly as required.

### 2. Why a nonfield domain cannot have a polynomial PID

#### Construct a proper ideal from a nonunit and the variable

The assertion is true. Choose a nonzero nonunit $a\in R$, which exists because $R$ is a domain but is not a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. Consider the ideal $I=(a,x)$ in $R[x]$. By the @[definition of a generated ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:generated-prime-max, its elements have the form $au(x)+xv(x)$. If $1$ belonged to $I$, setting $x=0$ in such an expression for $1$ would give $1=au(0)$ in $R$. This would give $a$ an inverse. Hence $I$ is proper.

#### Show that no polynomial can generate this ideal

Suppose $I=(f)$. Because $a\in I$, there is a polynomial $g$ with $a=fg$. Both factors are nonzero. By @[degree additivity in a domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree,

$$
0=\deg(a)=\deg(f)+\deg(g).
$$

Both degrees are nonnegative, so $f$ is a nonzero constant, say $c\in R$. Now $x\in I$ as well, so $x=ch(x)$. Comparing the coefficients of $x$ gives $1=c h_1$, where $h_1$ is the coefficient of $x$ in $h$. Thus $c$ is a unit. Its ideal would contain $1$, contradicting properness. We have exhibited an ideal of $R[x]$ that is not principal, which rules out a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh.
