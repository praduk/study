**Strategy.** Use the missing rational eigenvectors to prove invertibility and construct a cyclic basis. Read the columns from the cubic relation.

1. **Simplify the cubic relation.** If $A$ were singular, a nonzero rational vector in its kernel would be a $0$-eigenvector. Thus $A$ is invertible, and $A^3=-A$ implies $A^2=-I$.

2. **Construct a rational basis.** Choose $0\ne v\in\Q^2$. The vectors $v,Av$ are independent, since dependence would give $Av=cv$ for some rational $c$. They are therefore a basis (@cu:algebra:final-exam-prep:group-theory:s4-4:rk:finite-basis-tools).

3. **Identify the conjugacy class.** In that order $A$ sends the first basis vector to the second and the second to $-v$, so its matrix is exactly the one displayed. A rational change of basis is conjugation in $\mathrm{GL}_2(\Q)$ by @cu:algebra:final-exam-prep:group-theory:s4-4:rk:matrix-conjugation-basis.
