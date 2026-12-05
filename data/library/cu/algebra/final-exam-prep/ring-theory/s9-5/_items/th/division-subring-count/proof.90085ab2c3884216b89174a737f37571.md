**Adjoin one element at a time.** Begin with $V=\{0\}$, which is closed under subtraction and multiplication on the left by elements of $E$. If $x\in D\setminus V$, let $W=\{v+cx:v\in V,\ c\in E\}$. The distributive law shows that $W$ has the same two closure properties.

**Count the new choices.** If $v+cx=v'+c'x$ and $c\ne c'$, then $x=(c-c')^{-1}(v'-v)\in V$, a contradiction. Thus $c=c'$ and then $v=v'$. The @[product rule]cu:algebra:final-exam-prep:th:counting-product gives $|W|=|V|\,|E|$.

Since each enlargement strictly increases the size inside finite $D$, after some $k$ steps $V=D$. At least one step occurs because $1\ne0$.
