### (a) Compute the norm in integer coordinates

Since $\omega^3=1$ and $\omega\ne1$, factoring $\omega^3-1$ gives $\omega^2+\omega+1=0$. We can therefore reduce every higher power to an integer combination of $1$ and $\omega$. Write $\alpha=m+n\omega$ with $m,n\in\Z$. The relation $|\omega|^3=1$ gives $|\omega|=1$, so $\overline\omega=\omega^{-1}=\omega^2$. Multiplying out and using $\omega+\omega^2=-1$ gives

$$
f(\alpha)=m^2-mn+n^2
=\left(m-\frac n2\right)^2+\frac{3n^2}{4}.
$$

In the multiplication, the mixed terms are $mn(\omega+\omega^2)=-mn$ and the last term is $n^2\omega^3=n^2$. The first expression is an integer. The second is nonnegative and vanishes only when $m=n=0$. Also $f(\alpha\beta)=f(\alpha)f(\beta)$ because @[complex conjugation]cu:algebra:final-exam-prep:df:number-systems preserves products.

### (b) Round the quotient in the two lattice coordinates

For $\beta\ne0$, write $\alpha/\beta=\alpha\overline\beta/f(\beta)=a+b\omega$. Here $a,b$ are rational because the numerator is in $R$ and the denominator is a positive integer. Choose nearest integers $m,n$ to $a,b$, and use $q=m+n\omega\in R$ as the quotient. Put $u=a-m$ and $v=b-n$, so $|u|,|v|\le1/2$. Then

$$
|\alpha/\beta-q|^2=u^2-uv+v^2
\le u^2+|uv|+v^2\le\tfrac34.
$$

The remainder $r=\alpha-\beta q$ belongs to $R$. Since $r=\beta(\alpha/\beta-q)$, its squared @[modulus]cu:algebra:final-exam-prep:df:number-systems is at most $3f(\beta)/4<f(\beta)$. We have produced an allowed quotient and remainder for every such pair, proving @[Euclidean division]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.

### (c) Solve the norm-one equation

A @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit has norm one: the norms of a unit and its inverse are positive integers whose product is $f(1)=1$. Conversely $f(\alpha)=1$ gives the inverse $\overline\alpha\in R$. Thus it remains to solve $m^2-mn+n^2=1$.

The completed square in (a) gives $3n^2/4\le1$, leaving only $n=0,1,-1$. For $n=0$ we get $m=\pm1$. For $n=1$ the equation becomes $m(m-1)=0$, giving $m=0,1$. For $n=-1$ it becomes $m(m+1)=0$, giving $m=0,-1$. Thus the coordinate pairs $(m,n)$ give $1,-1,\omega,1+\omega,-\omega,-1-\omega$. Using $1+\omega=-\omega^2$, the six resulting units are $\boxed{\pm1,\ \pm\omega,\ \pm\omega^2}$.
