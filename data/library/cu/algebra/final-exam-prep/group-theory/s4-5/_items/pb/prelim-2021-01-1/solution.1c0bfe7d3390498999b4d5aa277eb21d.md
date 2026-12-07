### Below $p^2$, disjoint cycles account for all the factors of $p$

Let $k=\lfloor n/p\rfloor$. For $n<p^2$ the multiples $p,2p,\ldots,kp$ are precisely the integers from $1$ to $n$ divisible by $p$, and none contributes a second factor of $p$. Thus the largest power of $p$ dividing $n!$ is $p^k$, by the @[factorial count]cu:algebra:final-exam-prep:group-theory:s4-5:rk:factorial-count.

Partition $kp$ letters into $k$ blocks of $p$ letters and put a $p$-cycle on each block. Disjoint cycles commute. A product of powers of these cycles is the identity precisely when each exponent is zero modulo $p$, as one sees by looking at its action on each block separately. Thus the group they generate is $C_p^k$. It has the full @[Sylow order]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language $p^k$, and it is @[elementary abelian]cu:algebra:final-exam-prep:group-theory:s4-4:df:elementary-abelian. For $n<p$ the construction gives the trivial group. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, this proves the assertion for every Sylow subgroup.

### Starting at $p^2$, rows can be permuted as well as rotated

Label $p^2$ of the letters by $(i,j)\in\F_p^2$, and fix all unused letters. For each $i$, let $a_i$ cycle row $i$ by sending $(i,j)$ to $(i,j+1)$ and fixing the other rows. These cycles generate $H\cong C_p^p$. Let $b(i,j)=(i+1,j)$ shift whole rows. Conjugating the rotation of row $i$ by $b$ rotates row $i+1$, so $ba_ib^{-1}=a_{i+1}$. In particular $b$ and $a_0$ do not commute.

We still need the group they generate to have **prime-power order** before using @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment. The preceding relation lets us move each $b$ to the right in a word, so all elements are $hb^j$ with $h\in H$ and $0\le j<p$. The row shift determines $j$ because $h$ preserves each row. Cancelling $b^j$ then determines $h$. Thus there are exactly $p^p\cdot p=p^{p+1}$ elements. This nonabelian $p$-subgroup lies inside a Sylow subgroup. That Sylow subgroup, and hence every conjugate of it, is nonabelian.
