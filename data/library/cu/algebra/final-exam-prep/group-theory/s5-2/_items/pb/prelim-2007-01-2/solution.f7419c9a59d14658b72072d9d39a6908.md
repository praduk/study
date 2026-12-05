**Strategy.** Classify the abelian cases by invariant factors. In a nonabelian group choose an element of order four, then determine conjugation and the square of an element outside its subgroup.

1. **List the abelian groups.** Write $C_m$ for the cyclic group of order $m$. The @[the finitely generated abelian group theorem]cu:algebra:final-exam-prep:group-theory:s5-2:th:abelian-structure gives $C_8$, $C_4\times C_2$, and $C_2^3$, one for each partition of $3$. Their maximum element orders are $8,4,2$, respectively, by @[orders in direct products]cu:algebra:final-exam-prep:group-theory:s5-1:th:coordinates and @[orders of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders.

2. **Find a normal cyclic subgroup.** Now suppose $G$ is nonabelian. An element of order eight would generate $G$, and if all elements square to one then $ab=(ab)^{-1}=ba$. By @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange there is therefore $r$ of order four. Its subgroup is normal by @[the index-two criterion]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two.

3. **Determine conjugation.** For $s$ outside it, $G=\langle r,s\rangle$, and conjugation by $s$ must invert $r$. Otherwise it fixes $r$ and the generators commute. These are the only possibilities by @cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut.

4. **Determine the square outside the subgroup.** Also $s^2\in\langle r\rangle$ since the quotient has order two. It commutes with $s$, so inversion fixes it. Thus $s^2=1$ or $s^2=r^2$.

5. **Recognize the two models.** Every group element is uniquely $r^i$ or $r^is$ for $0\le i<4$. The inversion rule and the value of $s^2$ determine every product of these normal forms. In the first case the forms multiply as in $D_8$ by @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form. In the second they multiply as in $Q_8$ on sending $r\mapsto i$, $s\mapsto j$ by @cu:algebra:final-exam-prep:group-theory:s1-5:df:quaternions.

6. **Distinguish the groups.** Both models exist. The dihedral group has five involutions, whereas the quaternion group has just one by @cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-model. Neither can be an abelian type.
