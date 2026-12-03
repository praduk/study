**From a norm to a generator.** In any nonzero ideal $I$, choose $b\ne0$ of @[least norm]math:set:orders-well-orders:df:well-order. If some $a\in I$ were not divisible by $b$, the @[Dedekind–Hasse condition]cu:algebra:final-exam-prep:s8-2:df:pid-dh would give a nonzero element of $(a,b)\subseteq I$ of smaller norm. Thus $I=(b)$, and $(0)$ already has a generator.

**From a PID to a norm.** An increasing sequence of ideals in a @[PID]cu:algebra:final-exam-prep:s8-2:df:pid-dh stabilizes: the union is an ideal, and one term contains its generator. Given a nonzero nonunit $b$, place $(b)$ in a @[maximal ideal]cu:algebra:final-exam-prep:s7-4:th:maximal-exists $(p)$. Write $b=pc$. Then $(b)\subsetneq(c)$, since equality and @[cancellation]cu:algebra:final-exam-prep:s7-1:th:cancel-finite would make $p$ a unit. Repetition must stop by stabilization. Thus $b$ is a finite product of generators of maximal ideals times a unit.

Such a generator $p$ divides one factor of any product it divides, because @[maximal ideals are prime]cu:algebra:final-exam-prep:s7-4:th:quotient-tests. In two factorizations of the same element, the first generator on one side therefore divides a generator on the other. Their maximal ideals coincide, so the generators @[differ by a unit]cu:algebra:final-exam-prep:s8-1:th:gcd-ideals. Cancel and repeat. The number $\ell(b)$ of factors is consequently well defined and adds under multiplication. Put $\ell(u)=0$ for units.

Set $N(0)=0$ and $N(b)=2^{\ell(b)}$ for $b\ne0$. If $b\nmid a$, take $(a,b)=(d)$ and write $b=dt$. The factor $t$ is a nonunit, for otherwise $b\mid a$. Thus $0<N(d)<N(b)$ and $d\in(a,b)$ supplies the required element.

**A PID with no Euclidean norm.** Write $\delta=\sqrt{-19}$ and $\mathcal O=\Z[(1+\delta)/2]$. For $\alpha,\beta\in\mathcal O$, $\beta\ne0$, put $z=\alpha/\beta\notin\mathcal O$. By @[multiplicativity of the quadratic norm]cu:algebra:final-exam-prep:s7-1:df:domains-subrings, it suffices to find $s,t\in\mathcal O$ with $0<|sz-t|^2<1$. Then $s\alpha-t\beta\in(\alpha,\beta)$ has strictly smaller positive norm than $\beta$.

Write $z=(a+b\delta)/c$ with integers $a,b,c$, $c>0$, $\gcd(a,b,c)=1$. Here $c\ge2$. For $c\ge5$ use @[integer Bézout]math:num:divisibility:th:bezout-euclid twice to obtain $ax+by+cw=1$. Write $ay-19bx=cq+r$ with $|r|\le c/2$. Taking $s=y+x\delta$ and $t=q-w\delta$ gives $sz-t=(r+\delta)/c$. For $c=5$ its squared norm is at most $(4+19)/25$ since $|r|\le2$. For $c\ge6$ it is at most $1/4+19/36<1$. Both bounds are positive and the imaginary part is nonzero.

- If $c=2$, $a,b$ have opposite parity, since equal parity gives $z\in\mathcal O$. Take $s=1$ and $t=z-1/2\in\mathcal O$.
- If $c=3$, take $s=a-b\delta$. Then $sz=(a^2+19b^2)/3$ is nonintegral because the squares modulo $3$ are $0,1$ and $a,b$ are not both multiples of $3$.
- If $c=4$ and $a,b$ have opposite parity, the same $s$ gives $sz$ with odd numerator and denominator $4$. If both are odd take $s=(a-b\delta)/2\in\mathcal O$. Then $sz=(a^2+19b^2)/8$ is a half-integer since the numerator is $4$ modulo $8$.

In the last two cases choose an integer $t$ nearest to $sz$, giving $0<|sz-t|\le1/2$. This proves the Dedekind–Hasse condition. The preceding criterion makes $\mathcal O$ a PID, and the @[universal side divisor argument]cu:algebra:final-exam-prep:s8-1:th:side-divisor excludes Euclidean division.
