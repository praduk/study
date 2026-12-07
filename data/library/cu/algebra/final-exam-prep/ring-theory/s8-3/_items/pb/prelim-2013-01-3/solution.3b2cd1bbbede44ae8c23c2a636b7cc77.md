### Find a nonzero element divisible by arbitrarily large powers of two

Let $R$ be the specified @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring. The constant $2$ is not a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit in $R$: its only possible inverse in $\Q[x]$ is $1/2$, whose @[constant term]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions is not an integer. On the other hand, for each $n\ge1$ the polynomial $x/2^n$ has constant term zero and therefore belongs to $R$. Thus

$$
x=2^n(x/2^n)
$$

exhibits @[divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility by $2^n$ **inside** $R$ for every $n$. Also $x$ is a nonzero nonunit, since multiplying it by any polynomial gives constant term zero.

### Compare with what unique factorization would require

Suppose $R$ were a @[UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition. Then $2$, a nonzero nonunit, would have an @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element $\pi$. Write $2=\pi b$. The displayed equation would give $x=\pi^n b^n(x/2^n)$ for every $n$, so $\pi^n$ would divide $x$ for every $n$.

In a factorization of $x$ there are only finitely many factors. Let $m$ count the ones @[associated to]cu:algebra:final-exam-prep:ring-theory:s8-1:df:associates $\pi$, with $m=0$ if none occur. Taking $n=m+1$ in the last equation and factoring the nonzero cofactor gives another factorization of $x$ containing **at least** $m+1$ copies of $\pi$. This contradicts uniqueness up to order and associates. Hence the subring is not a UFD.
