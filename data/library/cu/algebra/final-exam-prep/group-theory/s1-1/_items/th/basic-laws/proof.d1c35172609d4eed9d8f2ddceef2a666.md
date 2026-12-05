Two identities $e,f$ satisfy $e=ef=f$. If $b,c$ both invert $a$, then $b=b(ac)=(ba)c=c$. This uniqueness and the defining equations give the inverse of an inverse. Multiplying $ab$ and $b^{-1}a^{-1}$ in either order gives $1$.

For associativity, let $L_n$ be the left-associated product. The product of $L_i$ for an initial block and the left-associated product of the next $j$ letters is $L_{i+j}$, by induction on $j$ using associativity at the last letter. In any parenthesization the final operation joins two shorter blocks. Induction on the total word length now gives $L_n$.

Left multiplication by $a^{-1}$ forces $x=a^{-1}b$ and right multiplication by $a^{-1}$ forces $y=ba^{-1}$. Substitution verifies both. Cancelling a common factor is an application of uniqueness.

**Uses** · @[group axioms and element order]cu:algebra:final-exam-prep:group-theory:s1-1:df:group · @[induction]math:set:naturals-recursion:th:natural-induction
