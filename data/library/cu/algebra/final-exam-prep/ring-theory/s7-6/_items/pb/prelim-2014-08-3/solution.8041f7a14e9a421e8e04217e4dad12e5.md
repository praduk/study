### (a) Prove the two inclusions

By definition, a member of the @[ideal product]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations $IJ$ is a finite sum of terms $ij$ with $i\in I$ and $j\in J$. Each term belongs to $I$ because it is a multiple of $i$, and to $J$ because it is a multiple of $j$. Both @[ideals]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal are closed under addition. This proves $IJ\subseteq I\cap J$ for any two ideals.

For the reverse inclusion, use exactly what @[comaximality]cu:algebra:final-exam-prep:ring-theory:s7-6:df:comaximal-products gives us: since $1\in I+J$, choose $u\in I$ and $v\in J$ with $u+v=1$. If $z\in I\cap J$, then

$$
z=z(u+v)=uz+zv.
$$

In $uz$ we use $u\in I$ and $z\in J$. In $zv$ we use $z\in I$ and $v\in J$. Thus each summand belongs to $IJ$, and so does $z$. The two inclusions give $IJ=I\cap J$.

### (b) An intersection strictly larger than the product

Take $I=J=(2)$ in $\Z$. The sum consists of even integers, so $I+J=(2)\ne\Z$. Their intersection is also $(2)$. Every product of two even integers is divisible by $4$, and every multiple $4k=2(2k)$ is such a product, so $IJ=(4)$. In particular $2$ belongs to the intersection and is missing from the product.
