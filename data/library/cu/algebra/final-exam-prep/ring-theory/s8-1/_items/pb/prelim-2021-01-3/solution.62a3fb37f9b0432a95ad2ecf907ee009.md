**Strategy.** Compute the squared complex absolute value, solve the norm-one equation, and round both lattice coordinates for division.

**(a)** From $\omega^3-1=(\omega-1)(\omega^2+\omega+1)$ obtain $\omega^2=-1-\omega$. Thus every element is $m+n\omega$ with $m,n\in\Z$. Since $|\omega|=1$, its complex conjugate is $\omega^{-1}=\omega^2$. Consequently

$$
f(m+n\omega)=(m+n\omega)(m+n\omega^2)
=m^2-mn+n^2=(m-n/2)^2+3n^2/4.
$$

This is an integer and is positive except at zero. Complex conjugation respects products, so $f$ is multiplicative.

**(b)** For $\beta\ne0$ the suggested quotient has rational coordinates by (a). Choose integers $m,n$ closest to $a,b$ respectively and put $\gamma=m+n\omega$, $\delta=\alpha-\beta\gamma$. For $u=a-m$, $v=b-n$, both absolute values are at most $1/2$, so $u^2-uv+v^2\le3/4<1$. Thus $f(\delta)\le(3/4)f(\beta)<f(\beta)$, precisely @[Euclidean division]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.

**(c)** A @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit must have norm one by multiplicativity, and norm one gives the inverse $\overline\alpha\in R$. The displayed square completion forces $n=0,\pm1$. For $n=0$, $m=\pm1$; for $n=1$, $m=0,1$; for $n=-1$, $m=0,-1$. Using $1+\omega=-\omega^2$, the six units are $\{\pm1,\pm\omega,\pm\omega^2\}$.

**Definitions and results used** · @[Norm and units in a quadratic integer ring]cu:algebra:final-exam-prep:ring-theory:s7-1:th:quadratic-norm
