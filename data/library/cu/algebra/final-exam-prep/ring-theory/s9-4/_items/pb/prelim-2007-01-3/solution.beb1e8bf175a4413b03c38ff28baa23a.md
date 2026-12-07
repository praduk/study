### (i) Which fractions are units?

Put $h=x^2+1$. Since $h$ is quadratic with no @[real root]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree, it is @[irreducible]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small. In the given @[ring of fractions]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-def a denominator is allowed precisely when $h$ does not divide it. By @[unique factorization in the polynomial ring]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean, for nonzero $p/q\in S$ we can write $p=h^e a$ with $e\ge0$ and $h\nmid a$. Then

$$
p/q=h^e u,\qquad u=a/q.
$$

For instance, $h^2(x+1)/(x-1)$ has $e=2$. The factor $(x+1)/(x-1)$ and its reciprocal both belong to $S$, since neither $x+1$ nor $x-1$ is divisible by $h$. Thus only the two copies of $h$ affect invertibility.

The element $u$ is invertible since $q/a$ also has an allowed denominator. The exponent $e$ is intrinsic. If $p/q=p'/q'$, cross-multiplication gives $pq'=p'q$. The denominators contain no $h$, so $p,p'$ contain exactly the same number of factors $h$.

Exponents add on multiplication. Hence if $e>0$ no product with this fraction can be $1$, whose exponent is zero. **The @[units]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit are precisely the fractions with numerator and denominator both coprime to $h$.**

### (ii) All the ideals

In a nonzero @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal $I$ choose a nonzero fraction $h^e u$ whose exponent is least. Such an exponent exists because it is a nonnegative integer. Multiplication by $u^{-1}$ gives $h^e\in I$, hence $(h^e)\subseteq I$. Conversely every nonzero member of $I$ has the form $h^j v$ with $j\ge e$, and equals $h^e(h^{j-e}v)$. Thus it lies in the @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $(h^e)$. The complete list is $(0)$ and $(h^e)$ for $e=0,1,2,\ldots$, including $S=(1)$. Distinct exponents give different ideals because the least exponent in $(h^e)$ is $e$.

### (iii) Unique factorization in $S$

The @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms is a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings since it lies in $\R(x)$. The element $h$ has exponent one, so in a factorization $h=ab$ one exponent must be zero. That factor is a unit by (i), proving $h$ irreducible. Every nonzero nonunit is $u h^e$ with $e\ge1$. For $e>1$ this @[splits]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element into nonunits, so all @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element are unit multiples of $h$. In any factorization into irreducibles each factor contributes one to the exponent, forcing exactly $e$ factors. This proves the @[UFD property]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition.

### (iv) Two different maximal ideals over $\C$

Over $\C$ the @[polynomial]cu:algebra:final-exam-prep:ring-theory:s7-2:df:ring-constructions $h$ factors as $(x-i)(x+i)$. Allowed denominators vanish at neither $i$ nor $-i$. We can therefore evaluate a fraction at either point by dividing the two values. Equal fractions give equal values by cross-multiplication. Both maps onto $\C$ are @[surjective]cu:algebra:final-exam-prep:df:surjective-map, since all constants occur. For each map, the @[quotient by its kernel]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso is the @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field $\C$, making its @[kernel maximal]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field. The kernels are different: $x-i$ vanishes at $i$ and takes the nonzero value $-2i$ at $-i$. Thus there is no unique @[maximal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:maximal-ideal.
