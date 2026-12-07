### (a) Why the Sylow number must be fifteen

By @[Sylow's theorem]cu:algebra:midterm-3:sylow:th:mt3-sylow, $120=8\cdot15$ gives Sylow $2$-subgroups of order eight. Their number $n_2$ divides fifteen and is odd. Thus $n_2\in\{1,3,5,15\}$. If $n_2=1$, the unique subgroup is @[normal]cu:algebra:midterm-3:sylow:th:mt3-sylow-normality, contradicting the assumed @[simplicity]cu:algebra:midterm-3:foundations:df:mt3-simple since $1<8<120$.

If $n_2>1$, let $G$ permute the Sylow subgroups by conjugation. Sylow conjugacy makes this action transitive, so it moves at least one subgroup. The resulting homomorphism $\rho:G\to S_{n_2}$ has proper kernel. Every kernel is normal, so simplicity makes the kernel trivial. The action is faithful.

For **any** permutation action $\varphi:G\to S_m$, the composite with sign has target of order two. A nontrivial composite would again have a proper normal kernel and hence be injective. This is impossible since $120>2$, so $\varphi(G)$ is contained in $A_m$. Equivalently, use the @[alternating-group action criterion]cu:algebra:midterm-3:foundations:th:mt3-simple-actions, since a @[simple group of composite order is nonabelian]cu:algebra:midterm-3:foundations:th:mt3-abelian-simple. Applying this to $\rho$ excludes $n_2=3,5$: neither $A_3$ of order three nor $A_5$ of order sixty can contain a subgroup of order $120$. Hence $n_2=15$.

### (b) Produce an intersection of order four

The @[Sylow (N)+ intersection corollary]cu:algebra:midterm-3:sylow:th:mt3-intersection applies when $n_p\not\equiv1\pmod{p^2}$. Here $p=2$ and $15\equiv3\pmod4$. It gives distinct Sylow subgroups $P,Q$ with $[P:P\cap Q]=[Q:P\cap Q]=2$. Setting $D=P\cap Q$, each of the two cosets in $P$ has $|D|$ elements, so $|D|=8/2=4$.

### (c) Determine the possible normalizer orders

A subgroup of @[index two is normal]cu:algebra:midterm-3:foundations:th:mt3-index-two, so $D$ is normal in $P$ and in $Q$. Thus conjugation by an element of either group preserves $D$. By the definition of the @[normalizer]cu:algebra:midterm-3:foundations:df:mt3-normalizer, this means $P,Q\le H=N_G(D)$. Because $P,Q$ are different subgroups of the same order, $Q$ has an element outside $P$. Hence $P<H$ strictly.

By @[Lagrange's theorem]cu:algebra:midterm-3:foundations:th:mt3-lagrange, $|H|=8d$ for some $d>1$, and $8d\mid120$. Dividing by eight gives $d\mid15$. The possibilities $d=3,5,15$ yield $|H|=24,40,120$.

### (d) The coset actions rule out the proper normalizers

If $|H|=120$, then $H=G$. Thus every element of $G$ preserves $D$ by conjugation, giving a proper normal subgroup of order four, contrary to simplicity.

If $|H|=24$, let $G$ act on the **set of five left cosets** of $H$, since $[G:H]=120/24=5$. Left multiplication sends $xH$ to $(gx)H$. This is well-defined because replacing $x$ by $xh$ for $h\in H$ gives the same coset after multiplication. Each $g$ acts by a permutation (the inverse is the permutation for $g^{-1}$), and composition corresponds to the group law. Thus we have a homomorphism $G\to S_5$. It is nontrivial since any $g\notin H$ carries $H$ to $gH\ne H$. By the kernel and sign arguments in (a), the homomorphism is injective and its image lies in $A_5$. Now $|S_5|=120$ would leave just enough room, but $|A_5|=60$ is too small for $120$ distinct images. This gives the contradiction.

Finally, if $|H|=40$, the same left action permutes $120/40=3$ cosets. It too is nontrivial and would embed $G$ in $A_3$ of order three. Each possible normalizer order contradicts simplicity, proving that no group of order $120$ is simple.
