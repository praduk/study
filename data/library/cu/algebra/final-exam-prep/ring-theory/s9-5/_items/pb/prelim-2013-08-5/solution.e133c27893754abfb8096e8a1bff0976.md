### Finite degree gives inverses inside $D$

The degree $[E:F]$ is the dimension of $E$ over $F$. Since $D$ contains $F$ and is a ring, multiplying any $x\in D$ by any scalar $c\in F$ gives another element of $D$. Together with addition and subtraction, this makes $D$ a vector subspace of $E$. It has finite dimension because any linearly independent set in $D$ is also linearly independent in $E$.

Fix $0\ne d\in D$. Multiplication by $d$ gives an $F$-linear map $L_d:D\to D$, since $d(cx+y)=c(dx)+dy$. If $dx=dy$, then $d(x-y)=0$ in the field $E$. Since $d\ne0$, @[cancellation]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite gives $x=y$. Hence $L_d$ is injective. The images of a basis under an injective linear map are linearly independent and have the same size as the basis. In a finite-dimensional space that many independent vectors form a basis. Thus these images span $D$, so $L_d$ is onto.

In particular $1\in F\subseteq D$ lies in its image. There is a $y\in D$ with $dy=1$, giving the required inverse inside $D$ itself. As this works for every nonzero $d$, $D$ is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field.

### A counterexample of infinite degree

Let $t$ be an indeterminate, take $F=\Q$, $D=\Q[t]$, and $E=\Q(t)$, the @[fraction field]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-field. The powers $1,t,t^2,\ldots$ are linearly independent over $\Q$, since a finite linear relation among them would be a zero polynomial with a nonzero coefficient. Thus $[E:F]$ is infinite. The nonzero polynomial $t$ has no inverse in $D$: for any nonzero polynomial $h$, the @[degree of its product]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree with $t$ is $1+\deg h\ge1$, whereas $1$ has degree zero. Thus this intermediate ring fails to be a field.
