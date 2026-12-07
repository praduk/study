### A faithful action on five points would identify $G$

Since $|G|=60$ is composite, $G$ is nonabelian by the @[classification of abelian simple groups]cu:algebra:midterm-3:foundations:th:mt3-abelian-simple. For a nontrivial action $\rho:G\to S_m$, its kernel is a proper normal subgroup. By @[simplicity]cu:algebra:midterm-3:foundations:df:mt3-simple the kernel must be trivial, so the action is faithful. Moreover $\operatorname{sgn}\circ\rho:G\to\{1,-1\}$ must be trivial. Otherwise it too would have trivial kernel, giving an impossible injection of a group of order sixty into one of order two. Thus $\rho(G)\le A_m$. This is the @[simple-group action criterion]cu:algebra:midterm-3:foundations:th:mt3-simple-actions.

For $m=5$, this gives an injection into $A_5$, and $|A_5|=5!/2=60$ forces the image to be the whole group. It therefore suffices to produce a nontrivial action on five points.

### First use the action on Sylow subgroups

As $60=4\cdot15$, each Sylow $2$-subgroup has order four. By @[Sylow's theorem]cu:algebra:midterm-3:sylow:th:mt3-sylow, the number $n_2$ is odd and divides $15$. Its candidates are $1,3,5,15$. A unique subgroup of order four would be @[normal]cu:algebra:midterm-3:sylow:th:mt3-sylow-normality, contradicting simplicity. For each larger count, conjugation acts transitively on the $n_2$ subgroups by Sylow conjugacy. Such an action is nontrivial because it moves the first subgroup to a second. If $n_2=3$, the criterion would embed $G$ in $A_3$ of order three, impossible. If $n_2=5$, the criterion gives $G\cong A_5$ as above.

### At $n_2=15$, use the intersection to find an index-five subgroup

Since $15\equiv3\pmod4$, the @[Sylow (N)+ intersection corollary]cu:algebra:midterm-3:sylow:th:mt3-intersection for $p=2$ supplies distinct Sylow subgroups $P,Q$ whose intersection $D$ has index two in each. Thus $|D|=4/2=2$. By @[index-two normality]cu:algebra:midterm-3:foundations:th:mt3-index-two both $P$ and $Q$ normalize $D$. The @[normalizer]cu:algebra:midterm-3:foundations:df:mt3-normalizer $H=N_G(D)$ therefore contains $P$ and an element of $Q$ outside $P$ (otherwise $Q\le P$ with equal orders, giving equality).

Consequently $|H|=4d$ for some $d>1$, and $4d\mid60$ by @[Lagrange's theorem]cu:algebra:midterm-3:foundations:th:mt3-lagrange. Thus $d\mid15$ and $|H|$ is $12$, $20$ or $60$. If $H=G$, then every group element normalizes the proper nontrivial subgroup $D$, contradicting simplicity.

For either remaining size, act on the left cosets of $H$ by $g\cdot xH=(gx)H$. This is nontrivial because an element outside $H$ moves the coset $H$. If $|H|=20$, the index is three, and the resulting injection into $A_3$ is impossible. Hence $|H|=12$, leaving exactly $60/12=5$ cosets. Their action gives the required injection into $A_5$, and equal orders again give $G\cong A_5$.
