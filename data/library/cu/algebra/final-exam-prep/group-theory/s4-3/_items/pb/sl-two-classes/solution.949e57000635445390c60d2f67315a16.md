### First classify the matrices under arbitrary invertible changes of basis

Put $F=\F_p$, $L=\GL_2(F)$ and $H=\mathrm{SL}_2(F)$. The @[scalar matrices]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes in $H$ are $I$ and $-I$, since $\det(aI)=a^2$ and $p$ is odd. They commute with every matrix, so they give two singleton classes.

Now take a nonscalar $A\in H$ and let $t=\operatorname{tr}(A)$. There is a vector $v$ for which $v,Av$ form a basis. Otherwise every nonzero vector would be an @[eigenvector]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue. Applying that observation to a basis $e_1,e_2$ and to $e_1+e_2$ forces the eigenvalues of $e_1,e_2$ to be equal, making $A$ scalar.

The @[characteristic polynomial]cu:algebra:final-exam-prep:group-theory:s1-4:df:characteristic-polynomial is $X^2-tX+1$. By @[Cayley–Hamilton]cu:algebra:final-exam-prep:group-theory:s1-4:th:cayley-hamilton, $A^2v=-v+tAv$. Thus on the basis $(v,Av)$ the columns of $A$ give

$$
A_t=\begin{pmatrix}0&-1\\1&t\end{pmatrix}.
$$

This nonscalar matrix has @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace $1$ for every $t\in F$. The @[characteristic polynomial is invariant under similarity]cu:algebra:final-exam-prep:group-theory:s1-4:th:characteristic-similarity, so its coefficient $-t$ distinguishes different @[traces]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-trace. We have exactly one nonscalar $L$-class for every trace. We next determine when this class splits into several $H$-classes.

### Which changes of basis can be made with determinant one?

Fix $A=A_t$ and write $C=C_L(A)$ for its @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal. Two matrices $gAg^{-1}$ and $hAh^{-1}$ in the $L$-class are conjugate by $k\in H$ precisely when $h^{-1}kg$ belongs to $C$. Indeed $k(gAg^{-1})k^{-1}=hAh^{-1}$ is equivalent to $(h^{-1}kg)A=A(h^{-1}kg)$. Taking $c=h^{-1}kg$ would give a member of $C$ of determinant $\det(g)/\det(h)$. Conversely, if $c\in C$ has this determinant, then $k=hcg^{-1}$ has determinant one and performs the required conjugation.

Thus the $H$-class depends exactly on the coset of $\det(g)$ modulo $\det(C)$ in $F^\times$. Every nonzero determinant occurs for some $g$, for example $g=\operatorname{diag}(d,1)$. Consequently the number of $H$-classes in this $L$-class is $[F^\times:\det(C)]$.

### Compute the determinants in the centralizer

A @[linear map]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map $B$ commuting with $A$ is determined by $Bv=xv+yAv$ because the image of the other basis vector must be $B(Av)=A(Bv)$. The map $xI+yA$ has these very images and commutes with $A$, so these are all the possibilities. Using $A_t$ above gives

$$
\det(xI+yA_t)=
\det\begin{pmatrix}x&-y\\y&x+ty\end{pmatrix}
=x^2+txy+y^2.
$$

Whenever this is nonzero, the map is invertible and belongs to $C$.

If $t=2$ or $-2$, the expression is $(x+y)^2$ or $(x-y)^2$. Its nonzero values are exactly the nonzero squares. Each square has two square roots, $a$ and $-a$, since $p$ is odd and $u^2=a^2$ implies $(u-a)(u+a)=0$. Thus the squares form a subgroup of size $(p-1)/2$ in $F^\times$. Its index is two. Each of these two exceptional traces contributes two nonscalar $H$-classes.

For any other trace, put $u=x+ty/2$ and $c=1-t^2/4\ne0$. The determinant becomes $u^2+c y^2$. Fix any desired $d\in F^\times$. Including zero, the squares $\{u^2:u\in F\}$ have $(p+1)/2$ values. The values $\{d-cy^2:y\in F\}$ also number $(p+1)/2$, since multiplication by $-c$ and addition of $d$ are bijective. The two sizes sum to $p+1$, greater than the size $p$ of $F$, so the sets meet. At a common value we have $u^2=d-cy^2$. Taking $x=u-ty/2$ recovers a matrix $xI+yA_t$ with determinant $d$. Thus all nonzero determinants occur, and each such trace gives just one $H$-class.

### Count the classes

There are two scalar classes, four nonscalar classes at traces $\pm2$, and one class at each of the other $p-2$ traces. Hence the count is

$$
\boxed{2+4+(p-2)=p+4}.
$$

The printed $p+2$ misses the splitting at the two exceptional traces. For example, $p=3$ already gives seven classes.
