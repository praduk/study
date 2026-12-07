### (i) Find the ideal left after factoring out $a$

The inclusion $I\subseteq(a)$ says that each element of $I$ has the form $ar$. Collect **all** multipliers that work by setting

$$
J=\{r\in R:ar\in I\}.
$$

This definition also works if a given element of $I$ has several such multipliers. To check that $J$ is an @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal, observe that $0\in J$. If $r,s\in J$, then $a(r-s)=ar-as\in I$. If $t\in R$ and $r\in J$, then $a(tr)=t(ar)\in I$.

We now have $I=aJ$. Indeed, every $ar$ with $r\in J$ belongs to $I$ by definition, and if $i\in I$, writing $i=ar$ shows that $r\in J$. Finally, an element of the @[ideal product]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations $(a)J$ is a finite sum $\sum (at_i)j_i=a\sum t_i j_i$, which lies in $aJ$. Each $aj$ in $aJ$ is itself one allowed product. Thus $I=(a)J$.

### (ii) A containment that cannot be written as a product

Take $I=(x)$ and $A=(x,y)$ in $\C[x,y]$. Clearly $I\subseteq A$. Suppose $AJ=(x)$. For each $j\in J$, we then have $yj\in(x)$ because $y\in A$. Set $x=0$ in that relation. It gives $y\,j(0,y)=0$ in the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-2:th:poly-degree $\C[y]$, so $j(0,y)=0$. The terms of $j$ that have no $x$ therefore all vanish, which means $x$ divides $j$. This proves $J\subseteq(x)$.

Consequently $AJ\subseteq(x^2,xy)$. Indeed each generator product has the form $(xu+yv)(xw)=x^2uw+xyvw$, and finite sums remain in $(x^2,xy)$. If $x$ belonged to this last ideal, we could write $x=x^2u+xyv$, cancel $x$ in the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings $\C[x,y]$, and obtain $1=xu+yv$. @[Evaluation]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism at $(0,0)$ would give $1=0$. Hence $x\notin AJ$, contradicting $AJ=(x)$.
