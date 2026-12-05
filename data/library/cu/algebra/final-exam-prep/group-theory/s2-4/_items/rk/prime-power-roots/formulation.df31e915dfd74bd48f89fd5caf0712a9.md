Fix a prime $p$. Take the union of the groups of complex @[roots of unity]cu:algebra:final-exam-prep:group-theory:s1-1:df:roots-of-unity of orders dividing $p^m$, over all $m\ge0$. The groups are nested, so any two elements and their product and inverses lie in a common group. The union is a nontrivial abelian group.

**Extract a root.** Given an element $a$ of order $p^m$ and $k>0$, write $k=p^t u$ with $p\nmid u$. First choose $b$ of $p$-power order with $b^{p^t}=a$: if $a=e^{2\pi i j/p^m}$, take $b=e^{2\pi i j/p^{m+t}}$.

The @[inverse residue criterion]cu:algebra:final-exam-prep:th:invertible-residue gives an integer $v$ with $uv\equiv1\pmod{p^{m+t}}$ when $m+t>0$. Then $(b^v)^k=a$. For $m+t=0$ use $x=1$. Negative $k$ reduce to positive $k$ by inversion. This proves @[divisibility]cu:algebra:final-exam-prep:group-theory:s2-4:df:divisible.
