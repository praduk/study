Let $G$ have order $12$, and let $x,y\in G$ have order $6$. The subgroups $H=\langle x\rangle$ and $K=\langle y\rangle$ both have index $2$ in $G$, so both are normal.  If $H$ and $K$ are the same, we're done, so suppose they're not the same.

# Show $y$ commutes with $x^2$

Every element of a group of order $2$ has order $1$ or $2$, by Lagrange’s theorem. Thus every element squares to the identity.

In the quotient group $G/K$, the identity element is the coset $K$. Applying the preceding fact to the element $xK\in G/K$ gives
$$
(xK)^2=K.
$$

But multiplication of cosets gives
$$
(xK)^2=(xK)(xK)=x^2K.
$$
Therefore $x^2K=K$, which means exactly that $x^2\in K$.  So, $y$ commutes with $x^2$.

# Show $y$ commutes with $x^3$
Also, normality of $H$ implies that $yx^3y^{-1}\in H$. Conjugation preserves order, so this element has order $2$. But the cyclic group of order 6 $H$ has exactly one element of order $2$, namely $x^3$. Therefore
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
