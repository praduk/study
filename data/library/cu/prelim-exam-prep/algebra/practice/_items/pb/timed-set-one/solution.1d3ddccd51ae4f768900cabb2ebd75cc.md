### 1. Stabilizers of a transitive permutation group

#### (a) Carry a stabilizer from one point to another

Fix $x,y$ and choose $g\in G$ with $gx=y$, using @[transitivity]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action. If $h\in G_x$, then $(ghg^{-1})y=ghx=gx=y$. This proves $gG_xg^{-1}\subseteq G_y$. Conversely, if $k\in G_y$, then $(g^{-1}kg)x=g^{-1}ky=g^{-1}y=x$. Thus $g^{-1}kg\in G_x$ and $k\in gG_xg^{-1}$. Both inclusions prove $G_y=gG_xg^{-1}$.

#### (b) Why an abelian transitive permutation group has order $n$

If $G$ is abelian, conjugation changes no element, so (a) gives $G_y=G_x$ for all $y$. Now any element of $G_x$ belongs to every point stabilizer, hence fixes all $n$ points. Since $G$ is literally a subgroup of $S_n$, its only such permutation is the identity. Therefore $G_x=\{1\}$. Its orbit has all $n$ points by transitivity, so @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|G|=n\cdot1=n$.

#### (c) A noncyclic example on four points

Label four letters by the vectors of $\F_2^2$. For each $a\in\F_2^2$ take the translation $T_a(x)=x+a$. These form an abelian subgroup of $S_4$, since $T_aT_b=T_{a+b}=T_bT_a$, the identity is $T_0$, and each translation is its own inverse. There are four different translations, distinguished by their values at $0$.

The action is transitive because $T_{y-x}$ sends $x$ to $y$. For every nonzero $a$ we have $T_a^2=T_{2a}=T_0$, so all three nonidentity elements have order two. None can generate a group of order four. Thus this transitive abelian group is not cyclic.

### 2. Units and prime ideals of the localization at a prime

#### (a) Determine which fractions have inverses

Take $a/b\in A$ with $p\nmid b$. If $p\nmid a$, the reciprocal $b/a$ also has denominator prime to $p$ and hence belongs to $A$. Conversely, an inverse $c/d\in A$ would give $ac=bd$. The right side is not divisible by $p$, so $p$ cannot divide $a$. This proves the @[unit criterion]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit here: exactly the fractions whose numerator is prime to $p$ are units.

#### (b) Verify the proposed prime ideals

First $(0)$ is prime because $A$ is a subring of the field $\Q$, so a product can be zero only if a factor is zero. Next, the ideal $(p)$ consists exactly of the fractions with numerator divisible by $p$. Indeed, $a/b=p((a/p)/b)$ if $p\mid a$, and multiplying any allowed fraction by $p$ gives such a numerator. This property is independent of the representation, since cross-multiplication only introduces denominators prime to $p$.

By (a), $(p)$ consists of all nonunits, so $1\notin(p)$. If $(a/b)(c/d)\in(p)$, its numerator $ac$ is divisible by $p$. Primality of the integer $p$ gives $p\mid a$ or $p\mid c$. Thus at least one factor belongs to $(p)$, proving that it is a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal.

#### (b) Exclude any other prime ideal

Take a nonzero prime ideal $P$ and a nonzero element $a/b\in P$. A proper ideal contains no unit, since multiplying a unit by its inverse would put $1$ in the ideal. By (a), write $a=p^k a'$ with $k\ge1$ and $p\nmid a'$. Then $a/b=p^k u$ with $u=a'/b$ a unit. Multiplying by $u^{-1}$ gives $p^k\in P$. Repeatedly applying primality to $p\cdot p^{k-1}$ gives $p\in P$. Hence $(p)\subseteq P$. Every member of $P$ is a nonunit and we identified all nonunits with $(p)$, so $P\subseteq(p)$ as well. The complete list is $\boxed{(0),\ (p)}$.

### 3. All irreducible quartics over the two-element field

#### List the quartics with no linear factors

The only nonzero coefficient in $\F_2$ is $1$, so every quartic over this field is monic. Write it as $P=x^4+ax^3+bx^2+cx+d$. By the @[factor theorem]cu:algebra:final-exam-prep:ring-theory:s9-4:th:factor-theorem, avoiding a factor $x$ forces $P(0)=d=1$. Avoiding a factor $x+1$ forces $P(1)=a+b+c=1$, since the leading and constant ones cancel. Thus either exactly one of $a,b,c$ is $1$, or all three are $1$. The four candidates are

$$
\begin{gathered}
x^4+x^3+1,\qquad x^4+x^2+1,\qquad x^4+x+1,\\
x^4+x^3+x^2+x+1.
\end{gathered}
$$

#### Determine which candidate has a quadratic factor

If a quartic with no linear divisor is reducible, both factors must have degree two. Each must itself be irreducible, or it would give a linear factor. An irreducible quadratic over $\F_2$ must have constant term $1$, so write it $x^2+ux+1$. Its value at $1$ is $u$, so avoiding this last possible root forces $u=1$. Conversely $x^2+x+1$ has neither root and is @[irreducible by the quadratic test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small.

The only possible reducible candidate is therefore

$$
(x^2+x+1)^2=x^4+x^2+1,
$$

where the cross terms vanish in characteristic two. Removing it leaves precisely the three irreducibles

$$
\boxed{x^4+x+1,\qquad x^4+x^3+1,\qquad x^4+x^3+x^2+x+1.}
$$
