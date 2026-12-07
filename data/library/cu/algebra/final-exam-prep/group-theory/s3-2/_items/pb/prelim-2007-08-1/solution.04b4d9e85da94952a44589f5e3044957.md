Let $G$ have order $12$, and let $x,y\in G$ have order $6$. The @[subgroups]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup $H=\langle x\rangle$ and $K=\langle y\rangle$ both have @[index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index $2$ in $G$, so both are normal.  If $H$ and $K$ are the same, we're done, so suppose they're not the same.

# Show $y$ commutes with $x^2$

Every element of a @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group of order $2$ has order $1$ or $2$, by Lagrange’s theorem. Thus every element squares to the identity.

In the @[quotient group]cu:algebra:final-exam-prep:group-theory:s3-1:th:quotient-law $G/K$, the identity element is the @[coset]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets $K$. Applying the preceding fact to the element $xK\in G/K$ gives
$$
(xK)^2=K.
$$

But multiplication of cosets gives
$$
(xK)^2=(xK)(xK)=x^2K.
$$
Therefore $x^2K=K$, which means exactly that $x^2\in K$.  So, $y$ @[commutes]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group with $x^2$.

# Show $y$ commutes with $x^3$
Also, @[normality]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality of $H$ implies that $yx^3y^{-1}\in H$. @[Conjugation]cu:algebra:final-exam-prep:group-theory:s2-2:df:conjugation preserves order, so this element has order $2$. But the @[cyclic group]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic of order 6 $H$ has exactly one element of order $2$, namely $x^3$. Therefore
$$
yx^3y^{-1}=x^3,
$$
so $y$ commutes with $x^3$ as well.

# Conclusion
Since $y$ commutes with both $x^2$ and $x^3$, it commutes with
$$
x^3(x^2)^{-1}=x.
$$
Hence $xy=yx$.

$\blacksquare$
