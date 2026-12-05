**Strategy.** First bound the permutation image of the coset action by its possible prime divisors. Then use simplicity on the intersection of the two normal subgroups.

1. **Act on the cosets.** **(a)** For an index-$p$ subgroup $H$, the action on its cosets gives a transitive image $T\le S_p$ with order dividing $|G|$ by @cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action and @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. By transitivity $p\mid |T|$.

2. **Determine the permutation image.** Every other prime factor of $p!$ is smaller than $p$, hence cannot divide $|G|$, and $p$ occurs only once in $p!$. Thus $|T|=p$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. The kernel lies in $H$ and has the same index $p$, so it is $H$ and $H$ is normal (@cu:algebra:final-exam-prep:group-theory:s4-2:th:smallest-index).

3. **Intersect the simple subgroups.** **(b)** Both $H,K$ are normal. Their intersection is a proper normal subgroup of the simple group $H$, hence trivial (@[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series).

4. **Recover the factors.** The product $HK$ strictly contains $H$ and must be $G$ because $[G:H]$ is prime (multiply indices). Thus $|K|=p$ by the product formula and equality of the indices gives $|H|=p$ as well (@[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size). The two factors commute: for $h\in H,k\in K$, $hkh^{-1}k^{-1}$ belongs to both normal subgroups, hence is $1$. Therefore multiplication gives an isomorphism $H\times K\to G$, and both are cyclic by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.

5. **Count the subgroups.** Each nonidentity element now has order $p$; each order-$p$ subgroup contains $p-1$ such elements, and distinct ones intersect trivially. There are $(p^2-1)/(p-1)=p+1$ index-$p$ subgroups.
