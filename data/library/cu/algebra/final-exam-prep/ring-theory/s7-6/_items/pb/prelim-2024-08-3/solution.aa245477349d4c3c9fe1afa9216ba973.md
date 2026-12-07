### (a) Obtain two field coordinates from a Gaussian integer

Choose $I=(5)$. In $\F_5$ there are two choices for the image of $i$, namely $2$ and $-2$, since $2^2=(-2)^2=4=-1$. Use both choices at once:

$$
\phi:\Z[i]\longrightarrow\F_5\times\F_5,\qquad
a+bi\longmapsto(a+2b,\ a-2b)\pmod5.
$$

Substitution respects addition, and it respects multiplication because the defining relation $i^2=-1$ holds for each substitute. Hence this is a @[ring homomorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals to the @[product ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:product-ring.

For a target pair $(s,t)$ we need to solve $a+2b=s$ and $a-2b=t$ in $\F_5$. Adding and subtracting gives $a=(s+t)/2$ and $b=(s-t)/4$. Indeed $s+t=2a$ and $s-t=4b$. In $\F_5$ we have $2^{-1}=3$ and $4^{-1}=4$, so an explicit preimage is obtained with $a=3(s+t)$ and $b=4(s-t)$. Choosing integer representatives produces a @[preimage]cu:algebra:final-exam-prep:df:maps-and-images. Thus the map is onto. The same equations with $s=t=0$ say $a=b=0$ modulo five. The kernel is therefore exactly the @[Gaussian integers]cu:algebra:final-exam-prep:ring-theory:s7-1:df:quadratic-integers with both coefficients divisible by five, which form $(5)$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso now gives $\Z[i]/(5)\cong\F_5\times\F_5$.

### (b) A nonfield with a unique maximal ideal

Use $R=\Z/4\Z$. Its odd classes are @[units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit because $1^2=3^2=1$ modulo four. A @[proper ideal cannot contain a unit]cu:algebra:final-exam-prep:ring-theory:s7-4:th:unit-ideal-test, so every @[proper ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal is contained in $M=\{0,2\}=(2)$. This set is itself a proper ideal: it is closed under addition and multiplication by arbitrary residue classes, and it omits $1$. As it contains every proper ideal, it is the unique maximal one. Finally $2\ne0$ but $2^2=0$ in $R$. A @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field has no nonzero @[zero divisors]cu:algebra:final-exam-prep:ring-theory:s7-1:df:zero-divisor, so $R$ is not a field.
