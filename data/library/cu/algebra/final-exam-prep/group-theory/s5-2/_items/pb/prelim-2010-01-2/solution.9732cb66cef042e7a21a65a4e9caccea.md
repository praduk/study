### Two automorphisms force commutativity

Suppose $|\Aut(G)|=2$. The @[conjugation homomorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action identifies $G/Z(G)$ with the subgroup of @[inner automorphisms]cu:algebra:final-exam-prep:group-theory:s4-4:df:inner-automorphism. Its order divides two by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, so it is @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic (possibly trivial). Choose $gZ(G)$ generating this quotient. Every element of $G$ is then $g^i z$ for some integer $i$ and some central $z$. Two such elements commute because the powers of $g$ commute with one another and both central factors commute with everything. Hence $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group.

### A noncyclic abelian group would have at least three automorphisms

Suppose $G$ is noncyclic. The @[abelian group structure theorem]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure in invariant-factor form gives two cyclic direct factors $C_m,C_n$ with $1<m\mid n$. In additive notation define

$$
T(x,y)=(x+y\bmod m,\ y)
$$

on these factors, leaving any other factors fixed. The formula is well-defined because changing $y$ by $n$ does not change its residue modulo $m$. It is additive, and subtracting $y$ in the first coordinate gives its inverse. It differs from the identity because it takes $(0,1)$ to $(1,1)$.

If $G$ has @[an element of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order greater than two, inversion $g\mapsto-g$ is another automorphism since $G$ is abelian. Inversion moves that element, and it differs from $T$ because it keeps the first coordinate of $(0,1)$ zero. If every element has order at most two, the two selected factors both equal $C_2$. Now exchanging the coordinates sends $(0,1)$ to $(1,0)$, different from both earlier images. Each case gives a contradiction. Thus $G=C_n$ is cyclic.

### Which cyclic groups work?

An @[automorphism of a cyclic group]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut is specified by a generator image, so there are $\varphi(n)$ automorphisms. To solve $\varphi(n)=2$, for each prime power $p^a$ exactly $p^a-p^{a-1}=p^{a-1}(p-1)$ residues are units: exclude precisely the multiples of $p$. These counts multiply over distinct primes. Indeed, reduction from residues modulo $n$ to tuples modulo its prime-power factors is injective because divisibility by all the coprime factors implies divisibility by their product. The sets on both sides have $n$ elements, so every tuple occurs, and it is a unit exactly when every coordinate is a unit.

Thus each prime divisor $p$ contributes a factor divisible by $p-1$ to a product equal to two. Only $p=2,3$ can occur, with $2$ having exponent at most two and $3$ exponent at most one. Indeed the contribution from $2^a$ is $2^{a-1}$ when $a\ge1$, and the contribution from $3^b$ is $2\cdot3^{b-1}$ when $b\ge1$. Either factor must divide two. Thus $n=2^a3^b$ with $0\le a\le2$ and $0\le b\le1$, leaving $n=1,2,3,4,6,12$. Their totients are $1,1,2,2,2,4$, respectively. The complete list is therefore $\boxed{C_3,\ C_4,\ C_6}$.
