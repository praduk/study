### Choose an element of minimal factorization length

To prove that $R$ is a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh, we need one generator for each @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, including ideals we do not know to be finitely generated. The zero ideal is already $(0)$, so fix a nonzero ideal $I$.

For each nonzero $a\in I$, count the @[irreducible factors]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element in its @[UFD factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, with repetitions. @[Units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit have count zero. Uniqueness makes this count independent of how we write the factorization. Choose $a\in I$ with the smallest count; a least value exists in any nonempty set of nonnegative integers.

### Use the two-generator hypothesis on an arbitrary second element

Let $b\in I$. The hypothesis gives $(a,b)=(d)$. We have $d\in I$ because every linear combination of $a$ and $b$ belongs to $I$. Also $d\ne0$, since its ideal contains $a\ne0$. The inclusion $a\in(d)$ means $a=dc$ for some nonzero $c$.

The reason to use the ideal $(a,b)$ here is that its generator $d$ is simultaneously a divisor of $a$ and a linear combination of $a$ and $b$. The first fact controls its factor count. The second keeps it in $I$ where minimality applies.

If $c$ were a nonunit, its factorization would include at least one irreducible. Combining factorizations of $d$ and $c$ would give $a$ strictly more factors than $d$. But $d$ is a nonzero element of $I$, contradicting the minimal choice of $a$. Therefore $c$ is a unit, so $a$ and $d$ generate the same @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal. In particular $b\in(a,b)=(d)=(a)$. Since $b$ was arbitrary, $I\subseteq(a)$, while $a\in I$ gives $(a)\subseteq I$. This proves $I=(a)$.
