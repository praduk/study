### The matrices generate a quaternion Sylow subgroup

Work modulo five. The @[determinants]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace of $A$ and $B$ are $6\equiv1$ and $-4\equiv1$, so both matrices are in $G$. Squaring gives $A^2=\operatorname{diag}(4,9)=-I$ and $B^2=4I=-I$. Thus $A$ has order four. Conjugating a @[diagonal matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes by $B$ exchanges its diagonal entries, as the products show.

$$
BA=\begin{pmatrix}0&12\\2&0\end{pmatrix}
=\begin{pmatrix}3&0\\0&2\end{pmatrix}B.
$$

Since $2\cdot3\equiv1\pmod5$, the new diagonal matrix is $A^{-1}$. Multiplying on the right by $B^{-1}$ yields $BAB^{-1}=A^{-1}$.

The @[quaternion presentation]cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-presentation now gives a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms from $Q_8$ onto $\langle A,B\rangle$. We must check the matrices have not collapsed some elements of $Q_8$. The four powers $A^i$, $0\le i<4$, are distinct and diagonal. The matrices $A^iB$ are also distinct (cancel $B$), and all have zero diagonal with nonzero off-diagonal entries. We have eight distinct images from a @[group of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order eight, proving the homomorphism is an @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism. Because $120=8\cdot15$, this subgroup is @[Sylow]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language, and @[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy gives the same type $Q_8$ for every Sylow $2$-subgroup of $G$.

### The Sylow subgroups of $A_5$

The @[sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map has kernel $A_5$ @[of index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index two, so $|A_5|=60=4\cdot15$. Consider the four even permutations

$$
1,\quad u=(1\,2)(3\,4),\quad v=(1\,3)(2\,4),\quad w=(1\,4)(2\,3).
$$

The permutations $u,v$ have order two, and direct composition gives $uv=w=vu$. Thus $\langle u,v\rangle=\{1,u,v,w\}$ is isomorphic to $C_2\times C_2$. Its order is the full $2$-part of $60$, giving the Sylow type in $A_5$.

### Why $G$ cannot contain a copy of $A_5$

An embedding would send $\langle u,v\rangle$ to a four-element $2$-subgroup of $G$ with three distinct involutions. By @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment, this subgroup would lie in a copy of $Q_8$. But $Q_8$ has @[only one involution]cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-orders, namely $-1$. Thus such an embedding is impossible.
