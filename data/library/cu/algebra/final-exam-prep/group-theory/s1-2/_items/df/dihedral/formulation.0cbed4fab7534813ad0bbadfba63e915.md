For $n\ge3$, the **dihedral group** $D_{2n}$ is the @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group of rigid plane symmetries of a @[regular polygon]cu:algebra:final-exam-prep:group-theory:s1-1:df:roots-of-unity with $n$ vertices, with @[composition]cu:algebra:final-exam-prep:df:maps-and-images acting right to left. A rigid plane symmetry is a distance-preserving @[bijection]cu:algebra:final-exam-prep:df:map-properties of the plane carrying the polygon @[onto]cu:algebra:final-exam-prep:df:surjective-map itself. A rotation turns the plane about its center through a fixed angle. A reflection in a line fixes that line and interchanges the two sides by mirror symmetry.

**Convention.** The subscript is the group order. A square has four vertices and symmetry group $D_8$.

Label the vertices by $\Z/n\Z$ in cyclic order. Choose the following two symmetries.

- $r(j)=j+1$ rotates the polygon through one vertex.
- $s(j)=-j$ reflects the polygon in the axis through vertex $0$ and the center.

For elements $g,x$ in any group, **conjugation** of $x$ by $g$ means the element $gxg^{-1}$. Here $s^{-1}=s$, so conjugating $r$ by $s$ reverses the rotation. With these @[generators]cu:algebra:final-exam-prep:group-theory:s1-1:df:subgroups-and-generators, the @[presentation]cu:algebra:final-exam-prep:group-theory:s1-2:df:presentation is

$$
D_{2n}=\langle r,s\mid r^n=1,\ s^2=1,\ srs=r^{-1}\rangle .
$$

Dummit and Foote, third edition, §1.2, pp. 23–27.
