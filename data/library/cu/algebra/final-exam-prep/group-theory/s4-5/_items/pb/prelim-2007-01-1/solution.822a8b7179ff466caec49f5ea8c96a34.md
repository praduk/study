### Explicit Sylow subgroups of $S_4$ and $A_7$

Think of $1,2,3,4$ as the vertices of a square in cyclic order. Let $r=(1\,2\,3\,4)$ rotate it and let $s=(1\,3)$ reflect it. The four rotations $r^i$ and four reflections $r^is$ give the following @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form in $S_4$:

$$
\begin{gathered}
1,\quad (1\,2\,3\,4),\quad (1\,3)(2\,4),\quad (1\,4\,3\,2),\\
(1\,3),\quad(1\,4)(2\,3),\quad(2\,4),\quad(1\,2)(3\,4).
\end{gathered}
$$

These are all distinct, and eight is the largest power of two dividing $4!=24$. Thus $P=\langle r,s\rangle$ is a @[Sylow 2-subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language.

The stated map $\sigma$ leaves each even permutation alone and multiplies each odd one by $(5\,6)$. Indeed, this rule is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms by @[multiplicativity of sign]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map and disjointness of the supports, and it @[agrees with σ on the generators]cu:algebra:final-exam-prep:group-theory:s1-6:th:homomorphism-generators. Thus an explicit Sylow subgroup of $A_7$ is

$$
T=\sigma(P)=\langle(1\,2\,3\,4)(5\,6),\ (1\,3)(5\,6)\rangle.
$$

Injectivity gives it order eight, and $|A_7|=7!/2=8\cdot315$. Exactly the rotation $r$ and its inverse acquire @[cycle type]cu:algebra:final-exam-prep:group-theory:s4-3:df:cycle-type $(4,2,1)$ under $\sigma$.

### Each element of type $(4,2,1)$ belongs to exactly one Sylow $2$-subgroup

Fix such an $x$. It has @[order four]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order, so @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment gives a Sylow subgroup $S$ containing $\langle x\rangle$. This cyclic group has @[index two in S and is therefore normal]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two. Every possible $S$ must consequently lie in $N_{A_7}(\langle x\rangle)$. We will show that this @[normalizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer has room for only eight elements.

First count permutations commuting with $x$. If $y$ commutes with $x$, then $y(x^j a)=x^jy(a)$ for each letter $a$. Thus $y$ sends each cycle of $x$ onto a cycle of the same length. There is just one cycle of each length $4,2,1$, so $y$ preserves all three supports. Its value on a single letter of each cycle determines it there. This gives $4\cdot2\cdot1=8$ possibilities, each realized by independent powers of the @[disjoint cycles]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation. Exactly four are even because multiplication by the two-cycle of $x$ pairs each even one with an odd one.

An element normalizing $\langle x\rangle$ must send the generator $x$ to $x$ or $x^{-1}$. The kernel of this @[conjugation action]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action is the @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal just counted in $A_7$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso therefore bounds the normalizer's order by $4\cdot2=8$. It contains $S$ of order eight, so equals $S$. This proves uniqueness.

### Counting subgroups and their normalizers

Choose the four letters for the four-cycle, arrange them in a cycle, then choose two of the remaining three letters for the transposition. For a fixed choice of four letters, write the smallest one first in the cycle. Each ordering of the remaining three gives a different cycle, accounting for the factor $3!$. The two remaining letters chosen for the transposition determine it uniquely. Both a four-cycle and a transposition are odd, so each permutation being counted belongs to $A_7$. By the @[product rule]cu:algebra:final-exam-prep:th:counting-product the number of these permutations is

$$
\binom74\cdot 3!\cdot\binom32=630.
$$

Every Sylow subgroup is @[conjugate to T]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, so each contains exactly two of these permutations. Each permutation belongs to just one such subgroup. Dividing gives $n_2=630/2=315$. Finally the @[Sylow normalizer-index formula]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $|N_{A_7}(T)|=2520/315=8$. Since $T$ is contained in its normalizer and already has this size, $N_{A_7}(T)=T$, and the same holds for each conjugate.
