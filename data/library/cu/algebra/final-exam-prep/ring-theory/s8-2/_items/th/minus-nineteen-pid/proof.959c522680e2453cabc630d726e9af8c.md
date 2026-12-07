**Translate the norm inequality.** Write $\delta=\sqrt{-19}$ and $\mathcal O=\Z[(1+\delta)/2]$. For $\alpha,\beta\in\mathcal O$, $\beta\ne0$, put $z=\alpha/\beta\notin\mathcal O$. By @[multiplicativity of the quadratic norm]cu:algebra:final-exam-prep:ring-theory:s7-1:th:quadratic-norm, it suffices to find $s,t\in\mathcal O$ with $0<|sz-t|^2<1$. Then $s\alpha-t\beta\in(\alpha,\beta)$ has strictly smaller @[positive norm]cu:algebra:final-exam-prep:ring-theory:s8-1:df:positive-norm than $\beta$.

**Treat denominators at least five.** Write $z=(a+b\delta)/c$ with integers $a,b,c$, $c>0$, $\gcd(a,b,c)=1$. Here $c\ge2$. For $c\ge5$ use @[integer Bézout]cu:algebra:final-exam-prep:th:integer-bezout twice to obtain $ax+by+cw=1$. Write $ay-19bx=cq+r$ with $|r|\le c/2$. Taking $s=y+x\delta$ and $t=q-w\delta$ gives $sz-t=(r+\delta)/c$. For $c=5$ its squared norm is at most $(4+19)/25$ since $|r|\le2$. For $c\ge6$ it is at most $1/4+19/36<1$. Both bounds are positive and the imaginary part is nonzero.

**Treat denominators two, three, and four.**

- If $c=2$, $a,b$ have opposite parity, since equal parity gives $z\in\mathcal O$. Take $s=1$ and $t=z-1/2\in\mathcal O$.
- If $c=3$, take $s=a-b\delta$. Then $sz=(a^2+19b^2)/3$ is nonintegral because the squares modulo $3$ are $0,1$ and $a,b$ are not both multiples of $3$.
- If $c=4$ and $a,b$ have opposite parity, the same $s$ gives $sz$ with odd numerator and denominator $4$. If both are odd take $s=(a-b\delta)/2\in\mathcal O$. Then $sz=(a^2+19b^2)/8$ is a half-integer since the numerator is $4$ modulo $8$.

In the last two cases choose an integer $t$ nearest to $sz$, giving $0<|sz-t|\le1/2$. This proves the Dedekind–Hasse condition. @[The Dedekind–Hasse criterion]cu:algebra:final-exam-prep:ring-theory:s8-2:th:dh-criterion makes $\mathcal O$ a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh, and the @[universal side divisor test]cu:algebra:final-exam-prep:ring-theory:s8-1:th:minus-nineteen-non-euclidean excludes @[Euclidean division]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.
