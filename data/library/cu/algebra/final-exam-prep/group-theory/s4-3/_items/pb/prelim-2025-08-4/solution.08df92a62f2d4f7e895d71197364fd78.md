### Find a common $(p-1)$-dimensional block

Fix $A\in\GL_p(\Q)$ of order $p$. Since $A\ne I$, there exists $u$ with $v=(A-I)u\ne0$. Write $\Phi_p(t)=1+t+\cdots+t^{p-1}$. The identity $\Phi_p(t)(t-1)=t^p-1$ gives $\Phi_p(A)v=(A^p-I)u=0$.

The @[cyclotomic cyclic-basis theorem]cu:algebra:final-exam-prep:group-theory:s4-3:th:cyclotomic-cyclic-basis now gives $p-1$ independent vectors

$$
v,\ Av,\ \ldots,\ A^{p-2}v.
$$

Indeed, a nonzero relation among these vectors would give a polynomial of degree below $p-1$ killing $v$. Such a polynomial is coprime to the @[irreducible polynomial]cu:algebra:final-exam-prep:group-theory:s4-3:th:prime-cyclotomic-irreducibility $\Phi_p$, and their polynomial Bézout identity applied to $v$ would give $v=0$. In detail, if $h(A)v=0$ is the supposed relation, choose $a,b\in\Q[t]$ with $ah+b\Phi_p=1$. Then $v=a(A)h(A)v+b(A)\Phi_p(A)v=0+0$, contrary to our choice of $v$.

Call their span $W$. The map $A$ sends each listed basis vector to the next, except for the last, whose image $A^{p-1}v$ is minus the sum of the list by $\Phi_p(A)v=0$. Thus $W$ is invariant, and the matrix of $A$ on this basis is already determined independently of which $A$ we chose.

### Find a fixed vector outside $W$

The quotient $\Q^p/W$ has dimension one. The induced operator there is multiplication by some rational number $r$. Since $A^p=I$, we have $r^p=1$. Since $p$ is odd, the only real solution is $r=1$. Thus $Ay+W=y+W$ for every $y$.

Choose $y\notin W$ and average over its $p$ translates:

$$
z=\frac1p(y+Ay+\cdots+A^{p-1}y).
$$

Multiplication by $A$ cycles the summands because $A^py=y$, so $Az=z$. In the quotient each summand equals $y+W$, so their average is therefore $y+W\ne W$. In particular $z\notin W$.

Appending $z$ to the displayed basis of $W$ gives a rational basis of $\Q^p$. In it the matrix has the common $(p-1)$-dimensional block and a final one-dimensional identity block. Every order-$p$ matrix has this same representative. Explicitly, if $P^{-1}AP=D$ and $Q^{-1}BQ=D$ are the two @[changes of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis to that common matrix, then $B=(QP^{-1})A(QP^{-1})^{-1}$. Both bases are rational, so the conjugating matrix $QP^{-1}$ lies in $\GL_p(\Q)$.
