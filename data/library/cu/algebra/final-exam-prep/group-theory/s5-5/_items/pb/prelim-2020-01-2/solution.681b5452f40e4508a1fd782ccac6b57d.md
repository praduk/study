### (i) A normal Sylow subgroup and a complement

The @[Sylow counting conditions]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow give $n_p\mid2$ and $n_p\equiv1\pmod p$. Since $p$ is odd, $2$ cannot satisfy the congruence. Thus there is a @[unique normal Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal $P$ of order $p^2$. Choose a Sylow $2$-subgroup $H=\langle t\rangle$ of order two. The order of $P\cap H$ divides both $p^2$ and $2$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, so the intersection is trivial. The @[product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size gives $|PH|=2p^2=|G|$. Therefore $G=P\rtimes H$ by the @[internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split.

### (ii) Construct five groups by choosing $P$ and the action of $t$

Use the two @[groups of order p²]cu:algebra:final-exam-prep:group-theory:s4-3:th:order-prime-square, $P=C_{p^2}$ and $P=C_p\times C_p$, written additively. In each case the identity and inversion $w\mapsto-w$ are automorphisms whose square is the identity, so either can be the action of $t$. This gives four groups:

- $C_{p^2}\times C_2$ and $(C_p\times C_p)\times C_2$ with trivial action.
- $C_{p^2}\rtimes C_2$ and $(C_p\times C_p)\rtimes C_2$ with $t$ inverting all of $P$.

For a fifth, take $P=C_p\times C_p$ and let $t$ act by $(u,v)\mapsto(-u,v)$. This also squares to the identity, so it defines a @[semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect of the required order.

### Distinguish the five examples

The two @[direct products]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product are @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. Each of the other three is nonabelian because conjugation by $t$ moves some element of $P$ (for odd $p$, a nonzero coordinate differs from its negative). Also the unique Sylow $p$-subgroup is preserved under @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism. Its two possible types differ because only $C_{p^2}$ has @[an element of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order $p^2$. This distinguishes all but the last two nonabelian groups with $P=C_p\times C_p$.

To distinguish that pair, count involutions. None lies in $P$ since $P$ has odd order. Every remaining element has the form $wt$, whose square is $(wt)(wt)=w(twt^{-1})t^2$. Here $t^2=1$ and $twt^{-1}$ is the action of $t$ on $w$, denoted $t(w)$. Writing the operation in $P$ additively gives $(wt)^2=w+t(w)$. Under total inversion this is zero for all $p^2$ values of $w$. Under the fifth action it is $(u,v)+(-u,v)=(0,2v)$, zero exactly when $v=0$ because $p$ is odd. That gives only $p$ involutions. Thus the five groups are pairwise nonisomorphic as required.
