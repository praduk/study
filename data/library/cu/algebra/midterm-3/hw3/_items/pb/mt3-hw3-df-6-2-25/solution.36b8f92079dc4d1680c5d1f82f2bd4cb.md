**1. Reduce to even order.** Suppose $|G|$ is odd, and let $\ell$ be its smallest prime divisor. If $|G|=\ell^4$, its @[nontrivial center]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p would make the simple group $G$ abelian, hence of prime order. Thus $|G|$ has another prime divisor. Let $P$ be a Sylow $\ell$-subgroup.

If $|P|=\ell$ or $\ell^2$, then $P$ is cyclic or isomorphic to $C_\ell\times C_\ell$ by the @[classification at prime-square order]cu:algebra:final-exam-prep:group-theory:s4-3:th:order-prime-square. In particular $P\le C_G(P)$, so $|N_G(P)/C_G(P)|$ is prime to $\ell$. This quotient embeds in $\Aut(P)$ by @[conjugation]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action. In the @[cyclic case]cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut, every prime divisor of $|\Aut(P)|$ other than $\ell$ divides $\ell-1$. In the @[elementary abelian case]cu:algebra:final-exam-prep:group-theory:s4-4:th:elementary-aut, $|\Aut(P)|=(\ell^2-1)(\ell^2-\ell)$ by counting ordered bases. Every prime divisor other than $\ell$ divides $\ell-1$ or $\ell+1$. All such primes are smaller than $\ell$, since $\ell+1$ is even and $\ell\ge3$. None divides $|G|$. Thus $N_G(P)=C_G(P)$, so $P\le Z(N_G(P))$. The @[normal-complement lemma]cu:algebra:final-exam-prep:group-theory:s6-2:th:transfer-elementary yields a normal subgroup of order $[G:P]$, strictly between $1$ and $|G|$.

Otherwise $|P|=\ell^3$ and $|G|=\ell^3s$ for a prime $s>\ell$. The number $n_s$ of Sylow $s$-subgroups exceeds one by simplicity. It divides $\ell^3$ and is $1\bmod s$. Since $s$ divides neither $\ell-1$ nor $\ell+1$, neither $\ell$ nor $\ell^2$ can be $1\bmod s$. Thus $n_s=\ell^3$. These subgroups account for $\ell^3(s-1)$ nonidentity elements. The remaining $\ell^3$ elements must form $P$, making $P$ unique and normal. This rules out odd order.

**Alternative for step 1.** The permitted @[Feit–Thompson theorem]cu:algebra:midterm-3:central:th:mt3-feit-thompson would make a group of odd order solvable. A finite simple solvable group has prime order, whereas $|G|=p^2qr$ is composite.

**2. Deal with the possible powers of $2$, including repeated primes.**

- An order $2m$ with $m$ odd is impossible. In the left regular action, an involution acts as $m$ disjoint transpositions. The sign homomorphism is therefore onto $C_2$, with a proper nontrivial kernel.
- An order $16$ is impossible because a nontrivial finite $2$-group has nontrivial center and cannot be simple unless it has prime order.
- For order $8s$ with $s$ odd prime, $n_s>1$ divides $8$ and is $1\pmod s$. Thus either $s=3,n_s=4$, or $s=7,n_s=8$. In order $24$, the faithful action of a simple group on four Sylow $3$-subgroups would land in $A_4$: its sign map must be trivial. But $24\nmid12$. In order $56$, the $8\cdot6=48$ elements of order $7$ leave exactly $8$ elements, forcing a unique Sylow $2$-subgroup.
- For order $4s^2$ with $s$ odd prime, $n_s>1$ divides $4$ and is $1\pmod s$, forcing $s=3,n_s=4$. Order $36$ cannot embed in $S_4$.

The only remaining form is $|G|=4qr$ with distinct odd primes $q<r$.

**3. Use the largest prime and count.** Since $n_r>1$ divides $4q$ and $n_r\equiv1\pmod r$, the only possibilities are $n_r=2q$ or $4q$ (the divisors $2,4,q$ are excluded by $r>q\ge3$).

If $n_r=4q$, its subgroups account for $4q(r-1)$ nonidentity elements, leaving $4q$ elements including the identity. Thus

$$
n_q(q-1)\le4q-1.
$$

Since $n_q\ge q+1$, this implies $q^2\le4q$, so $q=3$. The same inequality then forces $n_q=4$. But a faithful degree-$4$ action is impossible since $r>3$ divides $|G|$ and not $4!$.

Hence $n_r=2q$. The congruence $r\mid2q-1$, together with $r>q$, gives $r=2q-1$. The nontrivial divisors of $4r$ eligible for $n_q$ are $4,r,2r,4r$; the divisor $2$ is excluded. Modulo $q$ these are $4,-1,-2,-4$. For one to equal $1$, the odd prime $q$ must be $3$ or $5$. If $q=5$, then $r=9$ is not prime. Therefore $q=3$, $r=5$, and $|G|=60$.

This proves the necessary order; it does not by itself classify simple groups of that order.

**Sources** · @[Four deep finite-group solvability criteria stated in the book]cu:algebra:final-exam-prep:group-theory:s6-1:th:deep-solvability · @[A finite simple solvable group has prime order]cu:algebra:midterm-3:central:th:mt3-simple-solvable · @[the Sylow theorems]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow · @[the uniqueness test for a normal Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal · @[Counting distinct prime-order subgroups]cu:algebra:midterm-3:sylow:th:mt3-prime-order-intersections · @[the regular action]cu:algebra:final-exam-prep:group-theory:s4-2:df:regular-core · @[the sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map · @[Faithful actions of simple groups and the alternating-group obstruction]cu:algebra:midterm-3:foundations:th:mt3-simple-actions · @[the center of a finite p-group and groups of order p²]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p · @[Cauchy’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:cauchy · @[Abelian simple groups have prime order]cu:algebra:midterm-3:foundations:th:mt3-abelian-simple.
