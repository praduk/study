### Reduce the classification to actions on a group of order five

Since $20=4\cdot5$, @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $n_5\mid4$ and $n_5\equiv1\pmod5$, so $n_5=1$. Call this @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality $P=\langle a\rangle\cong C_5$. Choose any Sylow $2$-subgroup $K$ of order four. The intersection $P\cap K$ is trivial by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, since its order divides both five and four. Thus $|PK|=5\cdot4=20$ by the @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size. By the @[internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split, $G\cong C_5\rtimes K$, with the action given by conjugation.

A @[group of order four]cu:algebra:final-exam-prep:group-theory:s4-3:th:order-prime-square is $C_4$ or $C_2\times C_2$. Write $\delta$ for the automorphism $a\mapsto a^2$. It generates $\Aut(P)$ because its successive exponent multipliers are $1,2,4,3$ modulo five, accounting for @[every possible automorphism]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut. In particular $\delta^2$ is inversion.

### Enumerate the actions of each possible $K$

If $K=C_4=\langle t\rangle$, its action is determined by the image of $t$. Choosing $t^{-1}$ in place of $t$ interchanges $\delta$ and $\delta^3$. This leaves three cases:

- $t$ acts trivially, giving $C_5\times C_4\cong C_{20}$ by @[coprimality]cu:algebra:final-exam-prep:group-theory:s5-2:th:coprime-cyclic.
- $t$ acts by inversion, giving $C_5\rtimes C_4$ with action image of order two.
- $t$ acts by $\delta$, giving $C_5\rtimes C_4$ with @[faithful action]cu:algebra:final-exam-prep:group-theory:s1-7:df:faithful-action (image of order four).

If $K=C_2\times C_2$, every element squares to one, so its image can contain only $1,\delta^2$. The trivial action gives $C_5\times C_2\times C_2$. For a nontrivial action, the kernel has order two. Choose a generator $v$ of the kernel and an element $u$ outside it. Then $u,v$ generate $K$, with $u$ inverting $a$ and $v$ commuting with $a$. The group $\langle a,u\rangle$ is the @[dihedral group of order ten]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-presentation. Its ten elements are $a^i u^j$, $0\le i<5$, $0\le j<2$. The element $v$ commutes with $a$ because it acts trivially and with $u$ because $K$ is abelian. Projecting $G=C_5\rtimes K$ onto $K$ sends every $a^iu^j$ to $1$ or $u$, whereas it sends $v$ to $v$, a different element. Thus $v$ lies outside $\langle a,u\rangle$, so the product is $D_{10}\times C_2$.

All five actions define groups by the @[semidirect product construction]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect. Groups from different lists have different Sylow $2$-subgroup types, which an @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism preserves. Within each list, the order of the action image distinguishes the entries. Indeed $P$ is the unique subgroup of order five, and conjugation by $P$ acts trivially on $P$. Hence the order of the image of $K$ equals that of the whole group's action on $P$, which is preserved by every isomorphism.

### Exactly one type has no element of order ten

Every nonfaithful action above has an @[involution]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order $v$ in its kernel. It commutes with $a$, so $av$ has order ten: if $a^k=v^{-k}$, the common value is in $P\cap K=\{1\}$, forcing both $5\mid k$ and $2\mid k$.

For the faithful action an element $a^i t^j$ centralizes $P$ exactly when $t^j$ acts trivially, since $a^i$ already centralizes $P$. Faithfulness forces $t^j=1$, so $C_G(P)=P$. If an element $x$ had order ten, then $x^2$ would have order five and generate $P$. Since $x$ commutes with its own square, it would commute with all powers of $x^2$, putting $x\in P$. This contradicts $|P|=5$. Thus the faithful $C_5\rtimes C_4$ is the unique type with no element of order ten.
