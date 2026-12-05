**Strategy.** Pass the inversion relation to an abelian quotient and square the images of generators.

1. **Pass the inversion relation to the quotient.** Let $\pi:D(G)\to Q$ be the quotient map and $t$ the nonidentity element of the embedded $C_2$. By the @[semidirect product rule]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, $tgt^{-1}=g^{-1}$ for $g\in G$. In the abelian image conjugation is trivial, so $\pi(g)=\pi(g^{-1})=\pi(g)^{-1}$. Thus $\pi(g)^2=1$.

2. **Square an arbitrary quotient element.** Since $t^2=1$, also $\pi(t)^2=1$. Every $q$ is $\pi(g)\pi(t)^\epsilon$ with $\epsilon=0$ or $1$ and the two factors commute; hence $q^2=1$. Its @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order divides two, including the identity's order one.
