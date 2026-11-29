Let
$$
R=F[x,y]/(y^2-x), \qquad S=F[x,y]/(y^2-x^2).
$$

We will show that $R$ is an integral domain, while $S$ is not. Since being an integral domain is preserved under ring isomorphisms, this proves $R\not\cong S$.

**1. Show that $R$ is an integral domain.**

Consider the ring homomorphism
$$
\phi:F[x,y]\to F[y]
$$
defined by
$$
\phi(f(x,y))=f(y^2,y).
$$

This map is surjective, since every polynomial in $F[y]$ is in its image.

Furthermore,
$$
\ker\phi=(y^2-x).
$$

Indeed, by the division algorithm in $F[y][x]$, every polynomial $f(x,y)$ can be written as
$$
f(x,y)=q(x,y)(x-y^2)+r(y).
$$

Substituting $x=y^2$ gives
$$
\phi(f)=r(y).
$$

Thus $\phi(f)=0$ if and only if $r(y)=0$, which is equivalent to $f\in(y^2-x)$.

By the First Isomorphism Theorem,
$$
R=F[x,y]/(y^2-x)\cong F[y].
$$

Since $F$ is a field, $F[y]$ is an integral domain. Therefore $R$ is an integral domain.

**2. Show that $S$ is not an integral domain.**

Observe that
$$
y^2-x^2=(y-x)(y+x).
$$

Note that $y^2-x^2\in I$ where $I=(y^2-x^2)$.  However $y-x\notin I$ and $y+x\notin I$.  Therefore $I$ is not prime.
