### Nonzero scalar matrices give singleton classes

If $A=\lambda I_n$ is a @[scalar matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes with $\lambda\ne0$, then $A$ is invertible and commutes with every invertible matrix. Thus its @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy is exactly $\{\lambda I_n\}$. For $n=1$ this already accounts for every invertible matrix. Suppose henceforth that $n\ge2$ and $A$ has a finite conjugacy class.

### Use infinitely many changes of basis to force commutation

Fix indices $i\ne j$ and let $E=E_{ij}$ denote the matrix with just one nonzero entry, a $1$ in position $(i,j)$. It sends $e_j$ to $e_i$ and kills every other @[standard basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis vector. Hence $E^2=0$, so $S_t=I+tE$ is invertible with inverse $I-tE$ for every $t\in\C$.

The matrices $S_t A S_t^{-1}$ lie in a finite set, while $t$ ranges over infinitely many values. Thus two distinct $s,t$ give the same conjugate. Multiplying this equality on the left by $S_s^{-1}$ and on the right by $S_t$ shows that $S_s^{-1}S_t$ commutes with $A$. But

$$
S_s^{-1}S_t=(I-sE)(I+tE)=I+(t-s)E.
$$

Thus $(I+(t-s)E)A=A(I+(t-s)E)$. Expanding gives $A+(t-s)EA=A+(t-s)AE$. Subtracting $A$ and dividing by the nonzero scalar $t-s$ yields $AE_{ij}=E_{ij}A$. This holds for every $i\ne j$.

### Read the entries forced by these equalities

Write $A=(a_{kl})$. Apply $AE_{ij}=E_{ij}A$ to $e_j$. The left side is $Ae_i$, the $i$th column of $A$. On the right $E_{ij}$ takes the $j$th coordinate of $Ae_j$ and places it in position $i$, so we get

$$
Ae_i=a_{jj}e_i.
$$

For each $i$, choose any $j\ne i$. This equality forces every off-diagonal entry of column $i$ to vanish and its diagonal entry to equal $a_{jj}$. Because all distinct $i,j$ are allowed, all diagonal entries agree. Thus $A=\lambda I_n$, with $\lambda\ne0$ by invertibility. The singleton classes listed above are all the finite ones.
