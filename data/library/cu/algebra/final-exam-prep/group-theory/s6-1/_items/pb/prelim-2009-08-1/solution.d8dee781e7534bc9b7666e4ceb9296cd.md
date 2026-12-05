**Strategy.** Use polygon symmetry groups for the existence claims and push a central series through a quotient for the obstruction.

1. **Build the nonabelian example.** **(a)** The symmetry group $D_{48}$ of the regular $24$-gon has order $48$. Its reflection inverts the rotation of order $24$, so they do not commute (@[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form).

2. **Pass a central series to a quotient.** **(b)** Impossible. A central series $1=G_0\le\cdots\le G_r=G$ has $[G,G_i]\le G_{i-1}$ (@[Nilpotent group and its class]cu:algebra:final-exam-prep:group-theory:s6-1:df:nilpotent-class). Under the surjection $G\to G/N$, the images still form a series from $1$ to $G/N$, and commutators of images are images of commutators. It is therefore a central series for the quotient, proving nilpotence.

3. **Count reflection subgroups.** **(c)** Use $G=D_{10}$ and $p=2$. Each of the five reflections is an involution and generates its own order-two subgroup. All four nonidentity rotations have order five, so these are exactly the Sylow $2$-subgroups by @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form and @[Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language.
