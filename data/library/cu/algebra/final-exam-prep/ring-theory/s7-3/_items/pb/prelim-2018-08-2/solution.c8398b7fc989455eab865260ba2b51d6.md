### (a) Build the inverse a coefficient at a time

Write $f=\sum_{i\ge0} a_i x^i$. If $fg=1$ with $g=\sum_{j\ge0}b_jx^j$, then the @[constant coefficients]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions satisfy $a_0b_0=1$, so $a_0\ne0$.

Conversely, suppose $a_0\ne0$. Set $b_0=1/a_0$. By the @[multiplication rule for formal series]cu:algebra:final-exam-prep:ring-theory:s7-2:df:series-definitions, the coefficient of $x^n$ in $fg$ for $n\ge1$ is

$$
a_0b_n+a_1b_{n-1}+\cdots+a_nb_0.
$$

It must be zero. At stage $n$ only $b_n$ is unknown, so set $b_n=-(a_1b_{n-1}+\cdots+a_nb_0)/a_0$. For instance the degree-one equation gives $b_1=-a_1b_0/a_0=-a_1/a_0^2$. Each later equation uses only finitely many previously determined coefficients. This determines a formal series with product $fg=1$, coefficient by coefficient. Thus the @[units]cu:algebra:final-exam-prep:ring-theory:s7-2:th:series-unit are exactly the series with nonzero constant term.

### (b) Isolate the smallest power of $x$ in the ideal

Every nonzero series has a first nonzero coefficient. If this occurs in degree $j$, factoring out $x^j$ leaves a series whose constant term is nonzero, hence a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit by (a).

Let $I$ be a nonzero proper ideal. Among its nonzero series choose one whose first nonzero degree $k$ is as small as possible. Write it as $x^k u$ with $u$ a unit. By @[ideal absorption]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, multiplying this element by $u^{-1}$ gives $x^k\in I$. Hence $(x^k)\subseteq I$.

In the other direction, every series in $I$ has zero coefficients below degree $k$, so we can factor $x^k$ out of each of them. This gives $I\subseteq(x^k)$. Thus $I=(x^k)$, and $k\ge1$ since $k=0$ would put $1$ in the proper ideal $I$.
