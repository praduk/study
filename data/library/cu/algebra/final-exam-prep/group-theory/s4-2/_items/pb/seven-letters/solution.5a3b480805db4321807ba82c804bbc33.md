**Strategy.** Build embeddings from disjoint cycles. For the two obstructions compare the required cycle lengths or point stabilizers with seven available letters.

1. **Embed the product of cyclic groups.** **(a)** Use $(1234)$ and $(56)$. Their orders are four and two, they commute by @[disjoint supports]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-decomposition, and no nonidentity power of one is a power of the other. Products of powers therefore give the indicated direct product.

2. **Embed the elementary abelian group.** **(b)** Likewise $(12),(34),(56)$ commute and their eight products give the three independently chosen swaps.

3. **Embed the square symmetries.** **(c)** The generators $(1234),(13)$ are a rotation and reflection of the square: the second inverts the first and lies outside its cyclic subgroup, giving exactly the eight square symmetries by @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form. See @cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations and @[disjoint cycle decomposition]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-decomposition.

4. **Exclude the cyclic group.** A permutation of order eight would require a cycle length divisible by eight by @[the cycle lcm formula]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order, impossible on seven letters.

5. **Exclude the quaternion group.** For $Q_8$, suppose it acts on seven letters. Each orbit has size dividing eight by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, hence size at most four. Its point stabilizer is therefore nontrivial. Every nontrivial subgroup of $Q_8$ contains $-1$: by @cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-model this is the only involution, and every order-four element squares to it. Thus $-1$ fixes every point, so the action cannot be faithful by @cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation. An embedding would give precisely such a faithful action.
