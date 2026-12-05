For $n\ge3$, the **dihedral group** $D_{2n}$ is the group of rigid plane symmetries of a regular $n$-gon, with composition acting right to left.

**Convention.** The subscript is the group order. A square has four vertices and symmetry group $D_8$.

Label the vertices by $\Z/n\Z$ in cyclic order. Choose the following two symmetries.

- $r(j)=j+1$ rotates the polygon through one vertex.
- $s(j)=-j$ reflects the polygon in the axis through vertex $0$ and the center.

With these generators, the @[presentation]cu:algebra:final-exam-prep:group-theory:s1-2:df:presentation is

$$
D_{2n}=\langle r,s\mid r^n=1,\ s^2=1,\ srs=r^{-1}\rangle .
$$

Dummit and Foote, third edition, §1.2, pp. 23–27.
