**Strategy.** Test the Camina condition on a central element. For the converse, identify conjugates with the values of a commutator homomorphism into a prime-order group.

1. **Test a central element.** Put $D=[G,G]$ (@cu:algebra:final-exam-prep:group-theory:s5-4:df:commutators). If a central $z$ lies outside $D$, its class is $\{z\}$ by @[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy and @[centralizers]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal; the Camina condition then gives $zD=\{z\}$, so $D=1$ and $G$ is abelian. Thus $Z(G)\le D$ for every **nonabelian** Camina group.

2. **Check both inclusion directions.** Abelian groups are Camina with $D=1\le Z(G)$; any nontrivial abelian group rules out $Z(G)\le D$ as a universal direction. Conversely $S_3$ has $D=A_3$: sign gives $D\le A_3$, and two noncommuting transpositions have a nonidentity 3-cycle as commutator. The transpositions are one class, exactly the other coset, whereas $Z(S_3)=1$ by @cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes. Thus $D\le Z(G)$ is not universal either.

3. **Compare the conjugacy class with a coset.** For (b) take $g\notin D=Z(G)$. Every conjugate lies in $gD$ by @cu:algebra:final-exam-prep:group-theory:s3-1:th:abelianization. More precisely $h^{-1}gh=g[g,h]$.

4. **Use the commutator map.** Since $D$ is central, $h\mapsto [g,h]=g^{-1}h^{-1}gh$ is a homomorphism into $D$: expand $[g,hk]=[g,k]\,k^{-1}[g,h]k=[g,k][g,h]$. The map is nontrivial since $g$ is @[noncentral]cu:algebra:final-exam-prep:group-theory:s2-2:df:center. Its image is therefore all of $D$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, since $|D|$ is prime. This proves the class equals the coset.
