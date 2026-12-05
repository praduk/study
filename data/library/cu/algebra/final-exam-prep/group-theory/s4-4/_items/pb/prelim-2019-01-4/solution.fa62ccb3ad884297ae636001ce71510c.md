**Strategy.** Conjugate by elementary shear matrices with infinitely many parameters. Finiteness forces commutation relations that determine the entries of the original matrix.

1. **Account for scalar matrices.** Each nonzero scalar matrix is central and gives a singleton class (@[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal, @[the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups). For $n=1$ these are all elements. Otherwise suppose $A$ has finite class.

2. **Conjugate by elementary shears.** For $i\ne j$, write $E=E_{ij}$ for the elementary matrix with a single $1$ at $(i,j)$, so $E^2=0$. For each $t\in\C$, $I+tE$ is invertible with inverse $I-tE$.

3. **Force commutation with each matrix unit.** Two distinct parameters $t,s$ must give the same conjugate of $A$. Thus $(I+sE)^{-1}(I+tE)=I+(t-s)E$ commutes with $A$. As $t-s\ne0$, so does $E$. This holds for every $i\ne j$.

4. **Compare entries.** Writing $A=(a_{kl})$, equality of $AE_{ij}$ and $E_{ij}A$ in position $(k,j)$ for $k\ne i$ forces $a_{ki}=0$, and position $(i,j)$ forces $a_{ii}=a_{jj}$. Thus $A$ is scalar. The complete list is $\{\lambda I_n\}$ for each $\lambda\in\C^\times$.
