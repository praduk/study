**Strategy.** Project onto the three possible eigenspaces using polynomials in the matrix. Their dimensions classify the conjugacy classes.

1. **Construct three projections.** Let $\omega=e^{2\pi i/3}$ and $\Lambda=\{1,\omega,\omega^2\}$. Since $A^3=I$, $A$ belongs to the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups, and similarity there is @[conjugacy]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy. For $\lambda\in\Lambda$ define

   $$
   P_\lambda=\tfrac13(I+\lambda^{-1}A+\lambda^{-2}A^2).
   $$

2. **Identify their images.** Using $A^3=I$ and $\lambda^3=1$ gives $AP_\lambda=\lambda P_\lambda$. Summing over $\lambda$ gives $\sum P_\lambda=I$ since $1+\omega+\omega^2=0$.

3. **Prove directness.** On a vector with $Av=\mu v$, the finite geometric sum gives $P_\lambda v=v$ if $\mu=\lambda$ and $0$ otherwise. Thus each vector splits uniquely into a sum of vectors in @[the three eigenspaces]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenspace. Existence follows by summing $P_\lambda v$, and applying each $P_\lambda$ to a proposed sum proves uniqueness.

4. **Write diagonal representatives.** Choose a basis in each eigenspace. By the @[direct-sum basis theorem]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-basis, their union is a basis. In this basis $A$ is diagonal with $a$ entries $1$, $b$ entries $\omega$, and $c$ entries $\omega^2$, where $a,b,c\ge0$ and $a+b+c=3$. All such matrices cube to $I$.

5. **Count multiplicity triples.** Distinct multiplicity triples cannot be conjugate since @[a change of basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:change-of-basis carries each $\lambda$-eigenspace isomorphically onto its counterpart. Conversely the same triple gives the same representative upon ordering the basis. There are $4+3+2+1=10$ classes, including $I$.
