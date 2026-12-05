Let $r(x_1,\ldots,x_p)=(x_2,\ldots,x_p,x_1)$.

**(a)** Choose the first $p-1$ entries freely. The @[inverse law]cu:algebra:final-exam-prep:group-theory:s1-1:th:basic-laws forces $x_p=(x_1\cdots x_{p-1})^{-1}$. Thus $|S|=|G|^{p-1}$ is divisible by $p$.

**(b)** The product after rotation is $x_1^{-1}(x_1\cdots x_p)x_1=1$, so $r$ preserves $S$.

**(c)** For the relation $\beta=r^j\alpha$, the exponents $0,-j$ witness reflexivity and symmetry. Adding exponents witnesses transitivity. Negative powers are available since $r^p=1$. These are the @[equivalence-relation axioms]math:set:relations-functions:df:equivalence-relation.

**(d)** A singleton class means $r\alpha=\alpha$. Comparing coordinates, this holds exactly for constant tuples $(x,\ldots,x)$, whose membership in $S$ says $x^p=1$.

**(e)** Let $t$ be the least positive period of a tuple. In @[division with remainder]math:num:divisibility:th:division-algorithm write $p=qt+u$ with $0\le u<t$. Then $r^u\alpha=r^p\alpha=\alpha$, forcing $u=0$. The first $t$ rotations are distinct, and the rest repeat them. Thus the class size $t$ divides the prime $p$ and is $1$ or $p$. The @[classes partition the set]math:set:relations-functions:th:equivalence-partition, so $k$ singletons and $d$ classes of size $p$ give $|G|^{p-1}=k+pd$.

**(f)** It follows that $p\mid k$. The identity tuple gives $k\ge1$, so $k\ge p$. A further singleton supplies $x\ne1$ with $x^p=1$. Its @[order divides the exponent]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents, hence equals $p$.
