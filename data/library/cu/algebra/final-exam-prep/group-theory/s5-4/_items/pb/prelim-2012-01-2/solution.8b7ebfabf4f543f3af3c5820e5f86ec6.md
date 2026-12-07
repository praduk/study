### (a) Test the Camina condition on a central element

Write $D=[G,G]$ for the @[commutator subgroup]cu:algebra:final-exam-prep:group-theory:s5-4:df:commutators. Suppose $z\in Z(G)$ lies outside $D$. Its @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy is the singleton $\{z\}$ because every conjugation fixes $z$. The Camina condition gives $zD=\{z\}$. Multiplying by $z^{-1}$ yields $D=\{1\}$. Thus all commutators are trivial and $G$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. We conclude that **every nonabelian Camina group satisfies $Z(G)\subseteq D$**.

The definition in this problem also allows abelian groups. In any such group $D=\{1\}$, each coset of $D$ is a singleton and each conjugacy class is a singleton. So $C_2$, for example, is Camina but has $Z(G)=G\not\subseteq D$.

The reverse inclusion is not universal either. In $S_3$, @[sign]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map kills all commutators, so $D\le A_3$. The elements $(1\,2)$ and $(2\,3)$ do not commute, so their commutator is a nonidentity member of $A_3$ and generates it since $|A_3|=3$. Thus $D=A_3$. Its only other coset consists of the three @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation, one @[conjugacy class by cycle type]cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes. Hence $S_3$ is Camina. Its @[center]cu:algebra:final-exam-prep:group-theory:s2-2:df:center is trivial because every nonidentity conjugacy class, for transpositions and for three-cycles, has more than one element. This gives $D\not\subseteq Z(G)$. Under the stated definition neither direction holds for all Camina groups.

### (b) Which elements can occur as conjugates?

Now suppose $D=Z(G)$ has prime order. Fix $g\notin D$, so $g$ is not central. As $h$ ranges over $G$, the conjugates of $g$ are

$$
h^{-1}gh=g[g,h],\qquad [g,h]=g^{-1}h^{-1}gh\in D.
$$

Thus the class is contained in $gD$. To prove equality it suffices to show that the values $[g,h]$ fill $D$.

Define $\psi(h)=[g,h]$. To compute its value on a product, expand the two factors on the right below. The middle $g$ and $g^{-1}$ cancel, as do $k$ and $k^{-1}$:

$$
\begin{aligned}
[g,k]\,k^{-1}[g,h]k
&=(g^{-1}k^{-1}gk)k^{-1}(g^{-1}h^{-1}gh)k\\
&=g^{-1}k^{-1}h^{-1}ghk=[g,hk].
\end{aligned}
$$

Since $[g,h]\in D=Z(G)$, its conjugate $k^{-1}[g,h]k$ equals $[g,h]$. The two commutators in $D$ also commute, so $[g,hk]=[g,k][g,h]=[g,h][g,k]$. Thus $\psi:G\to D$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms. Some $h$ fails to commute with $g$, so $\psi(h)\ne1$. Its image is a nontrivial subgroup of a @[prime-order group]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group and therefore equals $D$. Every element of $gD$ now occurs as a conjugate. Since $g\notin D$ was arbitrary, $G$ is Camina.
