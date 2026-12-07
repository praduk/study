### (a) Check the ideal conditions

An element is @[nilpotent]cu:algebra:final-exam-prep:ring-theory:s7-1:df:nilpotent if some positive power is zero. In particular $0\in N$. To prove $N$ is an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, it suffices to prove closure under subtraction and multiplication by arbitrary @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms elements.

Take $a,b\in N$ and choose $m,n\ge1$ with $a^m=b^n=0$. @[Commutativity]cu:algebra:final-exam-prep:ring-theory:s7-1:df:commutative-ring lets us use the @[binomial theorem]cu:algebra:final-exam-prep:ring-theory:s7-2:th:commuting-binomial on $(a-b)^{m+n-1}$. Every term contains a factor $a^i b^{m+n-1-i}$. If $i\ge m$ then $a^i=0$. If $i\le m-1$, the exponent of $b$ is at least $n$, so that term vanishes too. Thus $(a-b)^{m+n-1}=0$, proving $a-b\in N$. Finally, for any $r\in R$, commutativity gives $(ra)^m=r^m a^m=0$. This verifies absorption and proves the claim.

### (b) Two nilpotent matrices whose sum is invertible

In $M_2(\Q)$ take the @[matrix units]cu:algebra:final-exam-prep:ring-theory:s7-2:df:matrix-unit

$$
A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Both squares are zero. For instance $A$ sends the second basis vector to the first and sends the first to zero, so applying it twice kills both vectors. The roles of the vectors are reversed for $B$. Their sum exchanges the two standard @[basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis vectors, so $(A+B)^2=I$. Its even powers are $I$ and its odd powers are $A+B$. None is zero. The nilpotent elements in this ring therefore fail closure under addition, which every ideal must satisfy.
