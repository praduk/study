### In a UFD, compute the generator explicitly

Membership in $I_{a,b}$ means $b\mid ax$. Suppose $R$ is a UFD. Take a @[greatest common divisor]cu:algebra:final-exam-prep:ring-theory:s8-3:th:ufd-gcd $d$ of $a,b$ and write $a=da'$ and $b=db'$. Removing the minimum multiplicity of each irreducible from the two factorizations leaves $a'$ and $b'$ without any common @[irreducible factor]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element. Cancelling the nonzero $d$ gives

$$
b\mid ax\quad\Longleftrightarrow\quad b'\mid a'x.
$$

Indeed, $ax=by$ becomes $da'x=db'y$ for the same witness $y\in R$. Cancelling $d$ gives $a'x=b'y$, and multiplying back by $d$ gives the converse.

For $x\ne0$, every irreducible occurring in $b'$ must appear in $a'x$ with at least its multiplicity in $b'$. None can come from $a'$, so all these factors, with their multiplicities, must come from $x$. Thus $b'\mid x$. Conversely, $b'\mid x$ immediately implies $b'\mid a'x$. The same equivalence holds for $x=0$, which every nonzero element divides. Hence $I_{a,b}$ is the @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $(b')$.

### Conversely, show that every irreducible is prime

Assume every such @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal is principal. Take an irreducible $p$ and suppose $p\mid ax$ but $p\nmid a$. In particular $a\ne0$, so the hypothesis applies to $I_{a,p}=(c)$. We know $p\in I_{a,p}$ since $p\mid ap$. Thus $p=ct$ for some $t$. The element $c$ cannot be a unit: that would give $1\in(c)=I_{a,p}$, meaning $p\mid a$. Since $p$ is irreducible and $c$ is a @[nonunit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit, $t$ must be a unit. Therefore $(c)=(p)$. Now $p\mid ax$ says $x\in I_{a,p}=(p)$, so $p\mid x$. This proves the @[prime element condition]cu:algebra:final-exam-prep:ring-theory:s8-1:df:prime-element for $p$.

### Deduce uniqueness of factorization

Existence of a finite irreducible factorization is a hypothesis. To see uniqueness, compare two such factorizations of a nonzero nonunit. A first irreducible on the left divides the product on the right. Being prime, it divides one of the right-hand irreducibles, and irreducibility of that factor makes the two @[associates]cu:algebra:final-exam-prep:ring-theory:s8-1:df:associates. Move its unit into the overall unit and cancel the matched factor in the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. Repeat. Neither side can be left with a nonempty product of irreducibles equal to a unit, since a factor of a unit is itself a unit. Thus all the factors match up to order and associates. This is exactly @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition.
