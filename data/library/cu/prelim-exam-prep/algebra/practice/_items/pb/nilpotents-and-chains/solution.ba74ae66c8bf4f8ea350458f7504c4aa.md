### 1. The ideal of nilpotent elements and a counterexample

#### (a) Check the ideal conditions

An element is @[nilpotent]cu:algebra:final-exam-prep:ring-theory:s7-1:df:nilpotent if some positive power is zero. In particular $0\in N$. To prove $N$ is an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, it suffices to prove closure under subtraction and multiplication by arbitrary ring elements.

Take $a,b\in N$ and choose $m,n\ge1$ with $a^m=b^n=0$. Commutativity lets us use the @[binomial theorem]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial on $(a-b)^{m+n-1}$. Every term contains a factor $a^i b^{m+n-1-i}$. If $i\ge m$ then $a^i=0$. If $i\le m-1$, the exponent of $b$ is at least $n$, so that term vanishes too. Thus $(a-b)^{m+n-1}=0$, proving $a-b\in N$. Finally, for any $r\in R$, commutativity gives $(ra)^m=r^m a^m=0$. This verifies absorption and proves the claim.

#### (b) Two nilpotent matrices whose sum is invertible

In $M_2(\Q)$ take the @[matrix units]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit

$$
A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Both squares are zero. Their sum exchanges the two standard basis vectors, so $(A+B)^2=I$. Its even powers are $I$ and its odd powers are $A+B$. None is zero. The nilpotent elements in this ring therefore fail closure under addition, which every ideal must satisfy.

### 2. Descending chains, fields, and maximal ideals

#### (a) Use the descending chain to construct an inverse

Fix $0\ne a\in R$. Each multiple of $a^{j+1}$ is a multiple of $a^j$ because $ra^{j+1}=(ra)a^j$. Thus the @[principal ideals]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal form a descending chain

$$
(a)\supseteq(a^2)\supseteq(a^3)\supseteq\cdots.
$$

If every inclusion were strict, this chain would violate the @[descending chain condition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:descending-chain-condition. Choose $n\ge1$ with $(a^n)=(a^{n+1})$. Now $a^n\in(a^{n+1})$, so there is an $r\in R$ with $a^n=ra^{n+1}$. The element $a^n$ is nonzero because $a$ is nonzero and $R$ is a domain. We may therefore @[cancel]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite $a^n$ to get $1=ra$. This constructs an inverse for every nonzero $a$, proving that $R$ is a field.

#### (b) Pass the chain condition to a prime quotient

Let $P$ be any prime ideal. Its quotient $R/P$ is a domain by the @[prime ideal criterion]cu:algebra:final-exam-prep:ring-theory:s7-4:th:quotient-tests. It also satisfies DCC. Indeed, if ideals in the quotient formed an infinite strictly descending chain, take their preimages under $R\to R/P$. These are ideals of $R$ by @[ideal correspondence]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-correspondence. Each inclusion remains strict: a class belonging to the larger ideal but missing from the smaller one has a representative in the larger preimage and outside the smaller. This would give a forbidden chain in $R$.

Part (a) now applies to $R/P$ and makes it a field. An ideal with field quotient is @[maximal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field, so $P$ is maximal.
