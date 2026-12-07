### 1. Compute the degree and construct the four automorphisms

Write $s=\sqrt p$ and $t=\sqrt q$. A square in $\Q^\times$ has even exponent at every prime, since squaring doubles the prime exponents of numerator and denominator. By @[unique prime factorization]cu:algebra:final-exam-prep:th:prime-factorization, none of $p,q,q/p$ is a rational square. Thus $X^2-p$ is an irreducible quadratic over $\Q$, so $\Q(s)$ has basis $1,s$.

Could $t$ already lie in this field? If $t=x+ys$ with $x,y\in\Q$, then $q=x^2+py^2+2xys$. Comparison with the coefficient of $s$ on the left gives $2xy=0$. If $y=0$ we get $q=x^2$, and if $x=0$ we get $q/p=y^2$. Both are impossible. Thus $X^2-q$ has no root in $\Q(s)$: its only roots are $t$ and $-t$, and neither belongs to that field. The second adjunction has degree two. By the @[tower and product-basis theorem]cu:prelim-exam-prep:algebra:practice:th:extension-dimensions, $K$ has degree four, with basis $1,s,t,st$.

An automorphism fixing $\Q$ sends $s$ to a root of $X^2-p$, hence to $\pm s$. Independently, it must send $t$ to $\pm t$. All four sign choices work: prescribe the images on the basis by substituting the chosen signs. This gives a linear map that respects multiplication because every product of basis vectors reduces using $s^2=p$, $t^2=q$ and $st=ts$, and the substitutions preserve these rules. Each substitution is its own inverse. The four distinct automorphisms equal the extension degree, proving $K/\Q$ is @[Galois]cu:prelim-exam-prep:algebra:practice:th:root-substitutions. The two individual sign changes commute and each has order two, so the group is $C_2\times C_2$.

### 1. Characterize the elements generating the whole field

Write $z=c_0+c_1s+c_2t+c_3st$ in that basis. If at most one of $c_1,c_2,c_3$ is nonzero, then $z$ lies in $\Q(s)$, $\Q(t)$, or $\Q(st)$. Each has degree at most two because the square of its displayed generator is rational. Therefore such a $z$ cannot generate $K$.

Conversely, suppose at least two of these three coefficients are nonzero. Flipping $s$ alone changes the signs of $s,st$. Flipping $t$ alone changes $t,st$. Flipping both changes $s,t$. Each nonidentity substitution therefore changes the sign of at least one nonzero coefficient of $z$. By uniqueness of basis coordinates, none fixes $z$. Its four images are distinct, since if two automorphisms agreed on $z$, composing one with the inverse of the other would give a nonidentity automorphism fixing it.

Every image is a root of the minimal polynomial of $z$: apply its automorphism to the equation satisfied by $z$ and remember that all coefficients are rational. A polynomial with four distinct roots has degree at least four by the @[root bound]cu:algebra:final-exam-prep:ring-theory:s9-5:th:root-bound. Hence $[\Q(z):\Q]\ge4$. As $\Q(z)\subseteq K$ and $[K:\Q]=4$, the tower formula forces equality of the fields. The exact criterion is therefore **at least two of $c_1,c_2,c_3$ are nonzero**.

### 2. The Galois group for a primitive eighth root

Choose $\zeta=e^{\pi i/4}$. Any other primitive eighth root is $\zeta^j$ with $j$ odd, hence generates the same field: $j$ has an inverse modulo eight, so $\zeta$ is a power of $\zeta^j$. We have

$$
i=\zeta^2,\qquad \sqrt2=\zeta+\zeta^{-1},\qquad \zeta=(1+i)/\sqrt2.
$$

The first two identities put $i,\sqrt2$ in $\Q(\zeta)$, and the last gives the reverse inclusion. Thus $\Q(\zeta)=\Q(i,\sqrt2)$. The degree and sign-change proof above applies with $s=i,t=\sqrt2$: the three numbers that must be nonsquares are $-1,2$ and $2/(-1)=-2$. Negatives cannot be rational squares, and $2$ has odd prime exponent. Thus this field too has degree four and Galois group $C_2\times C_2$.

### 2. List all intermediate fields

Let $D$ be properly between $\Q$ and $\Q(\zeta)$. The tower formula forces $[D:\Q]=2$ because both factors of $4$ in the tower exceed one. Any $w\in D\setminus\Q$ generates $D$ by this degree count. Its minimal polynomial is quadratic, so its four images under the four sign substitutions take at most two distinct values. Thus two distinct automorphisms agree on $w$, and composing one with the inverse of the other gives a nonidentity automorphism fixing $w$ and all of $D$.

We can read each fixed field directly from the basis $1,i,\sqrt2,i\sqrt2$. Flipping $i$ alone forces the coefficients of $i$ and $i\sqrt2$ to vanish for an element to stay fixed, leaving $\Q(\sqrt2)$. Flipping $\sqrt2$ alone leaves $\Q(i)$. Flipping both leaves $\Q(i\sqrt2)=\Q(\sqrt{-2})$. These are three distinct quadratic fields by independence of the basis vectors. Since $D$ is contained in one of them and already has degree two, it equals that field. Including endpoints, the complete list is $\Q$, these three quadratic fields, and $\Q(\zeta)$.
