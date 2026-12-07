### (a) Determine the image of the coset action

Let $H$ have index $p$. Label its $p$ @[left cosets]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets, and let $\rho:G\to S_p$ be the @[coset action]cu:algebra:final-exam-prep:group-theory:s4-2:th:coset-action. Its image $T$ is transitive because $yx^{-1}$ sends $xH$ to $yH$. By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, $p$ divides $|T|$. Also, $|T|$ divides $|G|$ by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, and divides $p!$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange applied inside $S_p$.

Every prime dividing $|G|$ is at least $p$, whereas every prime dividing $p!$ is at most $p$. Moreover $p$ occurs just once in $p!$, because $p$ itself is its only multiple among $1,\ldots,p$. Consequently $|T|=p$. The kernel fixes all cosets, in particular $H$, so $\ker\rho\subseteq H$. Both have index $p$, hence the same finite order. Thus $H=\ker\rho$ is normal.

### (b) Identify the two direct factors

Both $H$ and $K$ are normal by (a). Their intersection is normal in $H$, because conjugating it by $h\in H$ preserves each of $H$ and $K$. It is proper in $H$ because the two subgroups are distinct and have the same finite order, so neither contains the other. By @[simplicity]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series, $H\cap K=\{1\}$.

Since $K$ is normal, $HK$ is a @[subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products. It properly contains $H$, and the prime index $[G:H]$ allows no intermediate subgroup by the @[index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower. Thus $G=HK$. The @[product-size formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size now gives $|G|=|H||K|$. Dividing by $|H|$ shows $|K|=|G|/|H|=[G:H]=p$. Since $K$ also has index $p$, we likewise obtain $|H|=|G|/|K|=p$.

For $h\in H$ and $k\in K$, the element $hkh^{-1}k^{-1}$ lies in $K$ since $K$ is normal, and lies in $H$ since it is $h(kh^{-1}k^{-1})$. Their intersection is trivial, so $hk=kh$. Consequently multiplication $H\times K\to G$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms. It is onto since $G=HK$, and its kernel is trivial since $hk=1$ implies $h=k^{-1}\in H\cap K$. Both factors have @[prime order and are cyclic]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group, giving

$$
G\cong\Z/p\Z\times\Z/p\Z.
$$

### Count the index-$p$ subgroups

An index-$p$ subgroup now has order $p$. Each nonidentity element generates one because multiplying both of its coordinates by $p$ gives zero, forcing its order to divide $p$. Two distinct subgroups of order $p$ cannot share a nonidentity element because that element would generate both. The $p^2-1$ nonidentity elements therefore fall into disjoint sets of $p-1$, one for each subgroup. There are $\boxed{(p^2-1)/(p-1)=p+1}$ such subgroups.
