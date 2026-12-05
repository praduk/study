**Strategy.** Count invertible matrices modulo $p$ by their columns. To pass from one power of $p$ to the next, count the fibers of the reduction map using its kernel.

1. **(a) Lift an invertible matrix.** Choose any lifts of its entries modulo $p^{n+1}$. Determinants commute with reduction because @[the determinant formula]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace expresses the determinant as a polynomial in the entries. The original determinant is a unit modulo $p^n$, so its reduction modulo $p$ is nonzero. The lifted determinant has the same nonzero residue. By @[the residue-ring invertibility test]cu:algebra:final-exam-prep:group-theory:s1-4:rk:early-matrix-lifts it is a unit and the lifted matrix is invertible. This proves surjectivity.
2. **(b) Compute the kernel as a group.** By @[kernel, image and fiber of a group homomorphism]cu:algebra:final-exam-prep:group-theory:s3-1:df:group-kernel-image the kernel consists exactly of $I+p^nB$ with $B$ an arbitrary matrix modulo $p$. Two such expressions agree modulo $p^{n+1}$ precisely when their $B$'s agree modulo $p$; each is invertible by step 1. Multiplication gives

   $$
   (I+p^nB)(I+p^nC)=I+p^n(B+C)\pmod{p^{n+1}},
   $$

   since $2n\ge n+1$. Thus $B\mapsto I+p^nB$ is a bijective homomorphism from the additive matrix group to the kernel, hence an @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism.
3. **(c) Count the base case.** Over $\F_p$, the invertible matrices are the ordered bases of $\F_p^m$. After $j$ independent choices, the span contains $p^j$ columns. By @[the ordered-basis count]cu:algebra:final-exam-prep:group-theory:s1-4:th:ordered-bases there are $\prod_{j=0}^{m-1}(p^m-p^j)$ invertible matrices.
4. **(d) Iterate.** By step 2 each kernel has $p^{m^2}$ elements because its $m^2$ entries are independent residues. Each reduction is onto, so @[the fiber formula]cu:algebra:final-exam-prep:group-theory:s3-1:th:fiber-theorem or @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives the same multiplicative factor $p^{m^2}$ in its domain size. Starting at $p$ and lifting $n-1$ times gives

   $$
   |\GL_m(\Z/p^n\Z)|=p^{m^2(n-1)}\prod_{j=0}^{m-1}(p^m-p^j).
   $$
