### The images of $G$ and the involution

Let $\pi:D(G)\twoheadrightarrow Q$ be the @[quotient map]cu:algebra:final-exam-prep:group-theory:s3-1:df:quotient-projection. View $G$ and $C_2=\langle t\rangle$ as subgroups of $D(G)$. By the @[semidirect product rule]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, $tgt^{-1}=g^{-1}$ for each $g\in G$. Applying $\pi$ gives

$$
\pi(g)^{-1}=\pi(t)\pi(g)\pi(t)^{-1}=\pi(g).
$$

The last equality holds because $Q$ is @[abelian]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group, so one can move $\pi(g)$ past $\pi(t)$ and cancel $\pi(t)\pi(t)^{-1}$. Multiplying by $\pi(g)$ yields $\pi(g)^2=1$. We also have $\pi(t)^2=\pi(t^2)=1$.

### Square an arbitrary element of the quotient

For $q\in Q$, choose a @[preimage]cu:algebra:final-exam-prep:df:maps-and-images in $D(G)$ by surjectivity. The preimage has the form $gt^\epsilon$ with $g\in G$ and $\epsilon=0$ or $1$, so $q=\pi(g)\pi(t)^\epsilon$. Its two factors commute in $Q$, giving

$$
q^2=\pi(g)^2\,\pi(t)^{2\epsilon}=1.
$$

Thus the @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order of $q$ is one if $q$ is the identity and two otherwise. In either case it divides two.
