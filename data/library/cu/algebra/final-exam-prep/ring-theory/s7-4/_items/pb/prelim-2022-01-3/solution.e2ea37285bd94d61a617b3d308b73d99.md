### Use a central element to generate a two-sided ideal

Assume $1\ne0$, as in the definition of a @[simple ring]cu:algebra:final-exam-prep:ring-theory:s7-4:df:simple-ring. The @[center]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-terminology consists of elements commuting with every element of $R$. It contains $0,1$ and is closed under subtraction and products: for example if $x,y$ are central then $(xy)r=x(ry)=(rx)y=r(xy)$. For subtraction the identity is $(x-y)r=xr-yr=rx-ry=r(x-y)$. Its elements commute with one another, so it is a @[commutative ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:commutative-ring with identity.

Fix $0\ne z\in Z(R)$ and consider $Rz=\{az:a\in R\}$. It contains $z=1z$ and is closed under differences. It is also a @[two-sided ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal. Left multiplication sends $az$ to $(ra)z$. On the right, centrality gives $(az)r=(ar)z$. Since $Rz$ is nonzero and there is no proper nonzero two-sided ideal, $Rz=R$.

### Show the inverse belongs to the center

As $1\in Rz$, there is $u$ with $uz=1$. Also $zu=uz=1$ since $z$ is central. To see that $u$ itself is central, start with $zr=rz$ for any $r$. Multiply this equality on the left and the right by $u$:

$$
(uz)ru=ur(zu),\qquad\text{hence}\qquad ru=ur.
$$

Thus $u\in Z(R)$. Every nonzero element of the center has its inverse in the center, which proves it is a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field. If the @[zero ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:zero-ring is allowed by the wording, its center is the zero ring and fails the field axiom $1\ne0$.
