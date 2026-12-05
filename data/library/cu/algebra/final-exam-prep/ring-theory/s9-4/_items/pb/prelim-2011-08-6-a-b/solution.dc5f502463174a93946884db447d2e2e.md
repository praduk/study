**(a) Test the possible rational roots.** Since the polynomial is monic and has constant term $-1$, the @[rational-root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:rational-root leaves only $1,-1$. Directly $f(1)=-1$ and $f(-1)=1$. The cubic is irreducible by the @[low-degree root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small.

**(b) Expose a factor by grouping the odd and even powers.** Write $A=x^3-2x$ and $B=x^2-1$, so that $f(x)=A+B$. Substitution and expansion give

$$
f(x^2-2)=x^6-5x^4+6x^2-1=A^2-B^2.
$$

Since $A^2-B^2=(A+B)(A-B)$ in $\mathbb Q[x]$, the quotient is $A-B=x^3-x^2-2x+1$.
