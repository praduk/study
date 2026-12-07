### What the proposed size would force

Suppose a class of $x$ had size $p^{e-1}$. Since $e>1$, this size exceeds one, so $x$ would be noncentral. Its @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal $C_G(x)$ is the subgroup fixing $x$ @[under conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation. The @[class-size formula]cu:algebra:final-exam-prep:group-theory:s4-3:th:class-size would give

$$
|C_G(x)|=\frac{|G|}{|\operatorname{Cl}_G(x)|}
=\frac{p^e}{p^{e-1}}=p.
$$

### Why this centralizer must be larger

Every element of $Z(G)$ commutes with $x$, so $Z(G)\le C_G(x)$. By the @[center theorem for finite groups of prime-power order]cu:algebra:final-exam-prep:group-theory:s4-3:th:center-p, $|Z(G)|\ge p$. In addition, $x$ itself belongs to $C_G(x)$, since it commutes with itself, while $x\notin Z(G)$. Thus $C_G(x)$ strictly contains a subgroup of size at least $p$. It cannot have order $p$, a contradiction.

In fact its order, as a divisor of $p^e$ by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, must be at least $p^2$: the divisors of $p^e$ are $1,p,p^2,\ldots,p^e$. Dividing $|G|$ by this lower bound on the centralizer gives $|\operatorname{Cl}_G(x)|\le p^e/p^2=p^{e-2}$ for noncentral $x$, and central elements have singleton classes. The proposed size is **impossible**.
