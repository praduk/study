### (a) A nonabelian group of order $48$

Take the symmetries of a regular $24$-gon. Its rotation $r$ by one vertex has order twenty-four. A reflection $s$ gives another twenty-four elements $r^is$ besides the twenty-four rotations, by the @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form. Thus the group has order forty-eight. Reflecting reverses the direction of rotation, so $srs^{-1}=r^{-1}$. Since $r$ has order greater than two, $r^{-1}\ne r$ and the two elements do not commute.

### (b) A quotient of a finite nilpotent group is nilpotent

There is no such example. If $G$ is @[finite nilpotent]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite, it is the @[direct product]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product of its Sylow subgroups $P_p$. Let $\pi:G\to G/N$ be the @[quotient map]cu:algebra:final-exam-prep:group-theory:s3-1:df:quotient-projection and fix a prime $p$ dividing $|G/N|$. Each $\pi(P_\ell)$ is normal in $G/N$ since $P_\ell$ is normal and $\pi$ is onto. Its order is a power of $\ell$ by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso.

The images of the Sylow factors generate $G/N$ and commute elementwise for different primes, since the original factors do. Their orders are pairwise coprime, so their product has order equal to the product of their orders. Indeed, when adjoining each factor its order is coprime to the product of the preceding orders, giving trivial intersection in the @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size. Therefore $\pi(P_p)$ has the full $p$-part of $|G/N|$. Every prime divisor of the quotient thus has a normal Sylow subgroup; the finite @[nilpotence]cu:algebra:final-exam-prep:group-theory:s6-1:df:nilpotent-class criterion proves $G/N$ is nilpotent. It also covers the trivial quotient.

### (c) A group with exactly five Sylow subgroups for one prime

Use the symmetries of a regular pentagon, of order ten, and take $p=2$. The @[Sylow order]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language is two, so it suffices to count @[elements of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order two: each generates a different two-element subgroup. Each of the five reflections squares to the identity. The four nonidentity rotations all have order five since they are nonidentity powers of a generator of prime order. Thus the five reflection subgroups are precisely the Sylow $2$-subgroups.
