Write $x=s^a r^b$ with $a\in\{0,1\}$ and $0\le b<n$. To commute with $s$, one needs
$$
s^{a+1}r^b=sx=xs=s^{a+1}r^{-b}.
$$
Thus $r^{2b}=1$. Dividing $2b$ by $n$ shows the remainder is zero, since $r$ has order $n$. As $n$ is odd, $n\mid b$, so $b=0$.

The only candidates are $1$ and $s$. The latter fails to commute with $r$, since $srs=r^{-1}\ne r$ for $n\ge3$. Hence only $1$ commutes with the whole group.

For even $n\ge4$, the same test permits $b=0,n/2$. A reflection $sr^b$ still conjugates $r$ to $r^{-1}$, while both candidate rotations commute with $s$ and $r$. The elements commuting with all of $D_{2n}$ are then $1$ and $r^{n/2}$.

**Uses** · @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form · @[group axioms and element order]cu:algebra:final-exam-prep:group-theory:s1-1:df:group · @[prime divisibility]math:num:divisibility:th:prime-factorization
