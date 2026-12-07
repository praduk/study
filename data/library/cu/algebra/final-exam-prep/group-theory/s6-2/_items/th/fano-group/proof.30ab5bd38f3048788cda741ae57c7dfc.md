**Existence.** The explicit matrix group has order $168$ by @[the linear description of Fano automorphisms]cu:algebra:final-exam-prep:group-theory:s6-2:th:fano-automorphisms and is simple by @[the simplicity proof for the matrix group]cu:algebra:final-exam-prep:group-theory:s6-2:th:simple-gl-three-two.

**Uniqueness.** Suppose $G$ is any simple group of order $168$. By @[Klein subgroup incidence]cu:algebra:final-exam-prep:group-theory:s6-2:th:incidence-168 and @[the unique-line theorem]cu:algebra:final-exam-prep:group-theory:s6-2:th:pair-lines-168 its two kinds of @[Klein subgroups]cu:algebra:final-exam-prep:group-theory:s2-5:df:lattice-examples form a seven-point incidence plane. By @[the coordinates of the seven-point plane]cu:algebra:final-exam-prep:group-theory:s6-2:th:coordinates-fano this plane is the @[Fano plane]cu:algebra:final-exam-prep:group-theory:s6-2:df:fano.

Conjugation in $G$ permutes the point and line classes separately. It preserves incidence because $P\le N_G(L)$ if and only if $gPg^{-1}\le N_G(gLg^{-1})$.

The resulting action is nontrivial because it is transitive on seven distinct point groups. Its kernel is normal, so simplicity makes the action faithful by @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series. Hence $G$ @[embeds]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms in the group of type-preserving automorphisms.

By @[the linear description of Fano automorphisms]cu:algebra:final-exam-prep:group-theory:s6-2:th:fano-automorphisms the target is $\GL_3(\F_2)$ and has order $168$. The subgroup image has this same order, so it equals the whole target. This proves uniqueness.
