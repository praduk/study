### January 2026. Rational canonical forms over $\F_3$

For a monic polynomial $d$ write $C(d)$ for its @[companion matrix]cu:prelim-exam-prep:algebra:linear-algebra:df:canonical-data. The @[rational canonical form theorem]cu:prelim-exam-prep:algebra:linear-algebra:th:smith-rational describes the required matrices by lists of nonconstant monic polynomials $d_1\mid d_2\mid\cdots\mid d_k$, called invariant factors. Their product must be the characteristic polynomial. Conversely, such a list gives the block diagonal matrix with blocks $C(d_1),\ldots,C(d_k)$, since a companion block has its defining polynomial as characteristic polynomial.

Over $\F_3$ factor by differences of squares:

$$
t^4-1=(t^2-1)(t^2+1)=(t-1)(t+1)(t^2+1).
$$

The first two factors are distinct since $1\ne-1$ in $\F_3$. The quadratic has no root: the only squares are $0$ and $1$, and neither is $-1=2$. By the @[quadratic root test]cu:algebra:final-exam-prep:ring-theory:s9-4:th:roots-small it is irreducible. Thus each irreducible occurs just once. If there were two or more invariant factors, any irreducible divisor of $d_1$ would also divide $d_2$, because $d_1\mid d_2$. It would occur at least twice in their product, which we have ruled out. Hence the only form is $\boxed{C(t^4-1)}$.

### January 2026. Rational canonical forms over $\F_2$

Here $-1=1$ and squaring a sum eliminates the cross terms. Hence $(t-1)^2=t^2+1$ and $(t-1)^4=t^4+1=t^4-1$. Write $u=t-1$. Every invariant factor must now be a power $u^e$ with $e\ge1$. Divisibility requires that the exponents be nondecreasing. Since the product is $u^4$, they must sum to four. Listing possibilities by the number of terms gives the following five forms:

- One term gives $C(u^4)$.
- Two terms give $\operatorname{diag}(C(u),C(u^3))$ or $\operatorname{diag}(C(u^2),C(u^2))$.
- Three terms give $\operatorname{diag}(C(u),C(u),C(u^2))$.
- Four terms give $\operatorname{diag}(C(u),C(u),C(u),C(u))$.

Every listed exponent pattern satisfies both requirements. The invariant factor lists are different, so uniqueness in the theorem shows no two listed forms are similar.

### August 2015. A commuting matrix is determined by one vector

With one invariant factor, the rational canonical form of $A$ is a single companion block. In its companion basis, the first vector $v$ generates the basis

$$
v,\ Av,\ A^2v,\ \ldots,\ A^{n-1}v.
$$

Indeed the companion block sends each basis vector except the last to the next one. Transferring that basis back to the original coordinates gives a @[cyclic vector]cu:prelim-exam-prep:algebra:linear-algebra:df:canonical-data $v$ for the original $A$.

Expand $Bv$ in this basis as $\sum_{j=0}^{n-1}c_jA^jv$. Defining $p(t)=\sum_{j=0}^{n-1}c_jt^j$ gives $Bv=p(A)v$. It remains to see why agreeing on this *one* vector suffices. Since $BA=AB$, induction gives $BA^k=A^kB$. And $p(A)$ commutes with $A^k$ because every power of $A$ commutes with every other. Thus for each basis vector $A^kv$,

$$
B(A^kv)=A^k Bv=A^k p(A)v=p(A)(A^k v).
$$

Linear maps agreeing on an entire basis agree everywhere. Therefore $\boxed{B=p(A)}$, the @[cyclic centralizer formula]cu:prelim-exam-prep:algebra:linear-algebra:th:centralizers-and-counts.
