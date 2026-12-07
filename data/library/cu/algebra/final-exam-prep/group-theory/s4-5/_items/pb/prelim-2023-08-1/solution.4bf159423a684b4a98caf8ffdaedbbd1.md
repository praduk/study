### Restrict the possible normalizer indices

Let $a$ have order $21$. By the @[order-of-a-power formula]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders, $a^3$ has order $21/\gcd(21,3)=7$. Thus $P=\langle a^3\rangle$ is a Sylow $7$-subgroup, since seven divides $504$ only once. Every power of $a$ commutes with $a^3$, so the @[normalizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer $N=N_G(P)$ contains $\langle a\rangle$, of order $21$.

The @[Sylow counting conditions]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow give $n_7=[G:N]$, $n_7\mid72$ and $n_7\equiv1\pmod7$. The divisors of $72$ are $1,2,3,4,6,8,9,12,18,24,36,72$. Of these only $1,8,36$ meet the congruence. If $n_7=36$, then $|N|=504/36=14$, too small to contain $\langle a\rangle$. If $n_7=8$, then $N$ itself has the desired index.

### When there is a unique subgroup of order seven

The remaining case is $n_7=1$, so $P$ is @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Form $G/P$, which has order $504/7=72=2^3\cdot3^2$. By @[Sylow existence]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-existence-local, it has a subgroup $Q$ of order nine. Let $\pi:G\to G/P$ be the @[quotient map]cu:algebra:final-exam-prep:group-theory:s3-1:df:quotient-projection. The @[subgroup correspondence]cu:algebra:final-exam-prep:group-theory:s3-3:th:fourth-iso yields a subgroup $\pi^{-1}(Q)$ of $G$.

To compute its size, note that each member of $Q$ is a coset of $P$ with seven elements. The nine cosets are disjoint, so their union $\pi^{-1}(Q)$ has $9\cdot7=63$ elements. Its index is $504/63=8$ as required.
