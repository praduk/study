### Every nonzero algebraic element lies in a finite multiplicative group

Take $a\ne0$ in the @[algebraic closure]cu:algebra:final-exam-prep:ring-theory:s9-5:df:algebraic-closure $F$. It is algebraic over $\F_2$, so it has a monic irreducible minimal polynomial $h$, say of degree $d$. Evaluation identifies $\F_2[a]$ with $\F_2[T]/(h)$ by the @[polynomial description of an algebraic element]cu:algebra:final-exam-prep:ring-theory:s9-5:df:early-quotient-roots. This quotient is a @[field]cu:algebra:final-exam-prep:ring-theory:s9-5:th:poly-quotient, and @[division with remainder]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-normal-form gives one representative $c_0+\cdots+c_{d-1}T^{d-1}$ per element. Each coefficient has two choices, so the field has $2^d$ elements.

Its multiplicative group has $2^d-1$ elements. By @[Lagrange's theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, the order of $a$ divides $2^d-1$, so $a^{2^d-1}=1$. Thus every nonzero $a$ is a root of unity, and its order is odd. In particular there are **zero** elements of any even order.

### Count elements of a given odd order

Fix an odd positive integer $n$. The polynomial $T^n-1$ splits in $F$ by algebraic closedness. Its derivative is $nT^{n-1}=T^{n-1}$ because $n$ is odd. A root of $T^n-1$ is nonzero, so this derivative is nonzero at every root. By the @[repeated-root criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:formal-derivative, all $n$ roots are distinct.

These roots form a group under multiplication: it contains $1$, and the product or inverse of elements whose $n$th powers are $1$ also has $n$th power $1$. It is a finite subgroup of the multiplicative group of a field, hence @[cyclic]cu:algebra:final-exam-prep:ring-theory:s9-5:th:finite-field-units. Write its elements as $1,g,\ldots,g^{n-1}$ for a generator $g$. The @[order of a power]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders gives $|g^j|=n/\gcd(n,j)$, so $g^j$ has exact order $n$ just when $\gcd(n,j)=1$. There are $\varphi(n)$ such residues, by the definition of Euler's totient. Every element of order $n$ belongs to this group since its $n$th power equals $1$.

Thus the count is $\boxed{\varphi(n)\text{ for odd }n,\quad 0\text{ for even }n}$. For $n=1$ the one element is $1$.
