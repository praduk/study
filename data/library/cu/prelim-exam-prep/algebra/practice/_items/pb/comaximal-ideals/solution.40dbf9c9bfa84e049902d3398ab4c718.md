### 1. The product and intersection of comaximal ideals

#### (a) Prove the two inclusions

By definition, a member of the @[ideal product]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations $IJ$ is a finite sum of terms $ij$ with $i\in I$ and $j\in J$. Each term belongs to $I$ because it is a multiple of $i$, and to $J$ because it is a multiple of $j$. Both ideals are closed under addition. This proves $IJ\subseteq I\cap J$ for any two ideals.

For the reverse inclusion, use exactly what @[comaximality]cu:algebra:final-exam-prep:ring-theory:s7-6:df:comaximal-products gives us: since $1\in I+J$, choose $u\in I$ and $v\in J$ with $u+v=1$. If $z\in I\cap J$, then

$$
z=z(u+v)=uz+zv.
$$

In $uz$ we use $u\in I$ and $z\in J$. In $zv$ we use $z\in I$ and $v\in J$. Thus each summand belongs to $IJ$, and so does $z$. The two inclusions give $IJ=I\cap J$.

#### (b) An intersection strictly larger than the product

Take $I=J=(2)$ in $\Z$. The sum consists of even integers, so $I+J=(2)\ne\Z$. Their intersection is also $(2)$. Every product of two even integers is divisible by $4$, and every multiple $4k=2(2k)$ is such a product, so $IJ=(4)$. In particular $2$ belongs to the intersection and is missing from the product.

### 2. A product of fields and a ring with one maximal ideal

#### (a) Obtain two field coordinates from a Gaussian integer

Choose $I=(5)$. In $\F_5$ there are two choices for the image of $i$, namely $2$ and $-2$, since $2^2=(-2)^2=4=-1$. Use both choices at once:

$$
\phi:\Z[i]\longrightarrow\F_5\times\F_5,\qquad
a+bi\longmapsto(a+2b,\ a-2b)\pmod5.
$$

Substitution respects addition, and it respects multiplication because the defining relation $i^2=-1$ holds for each substitute. Hence this is a ring homomorphism to the @[product ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:product-ring.

For a target pair $(s,t)$ we need to solve $a+2b=s$ and $a-2b=t$ in $\F_5$. Adding and subtracting gives $a=(s+t)/2$ and $b=(s-t)/4$. Both divisions are possible in $\F_5$, and choosing integer representatives produces a preimage. Thus the map is onto. The same equations with $s=t=0$ say $a=b=0$ modulo five. The kernel is therefore exactly the Gaussian integers with both coefficients divisible by five, which form $(5)$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso now gives $\Z[i]/(5)\cong\F_5\times\F_5$.

#### (b) A nonfield with a unique maximal ideal

Use $R=\Z/4\Z$. Its odd classes are units because $1^2=3^2=1$ modulo four. A @[proper ideal cannot contain a unit]cu:algebra:final-exam-prep:ring-theory:s7-4:th:unit-ideal-test, so every proper ideal is contained in $M=\{0,2\}=(2)$. This set is itself a proper ideal: it is closed under addition and multiplication by arbitrary residue classes, and it omits $1$. As it contains every proper ideal, it is the unique maximal one. Finally $2\ne0$ but $2^2=0$ in $R$. A field has no nonzero zero divisors, so $R$ is not a field.
