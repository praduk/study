Let $H\le G$. Its **core** is $\operatorname{core}_G(H)=\bigcap_{x\in G} xHx^{-1}$. Taking $x=1$ shows that it lies in $H$. Conjugation permutes the intersection factors, so the core is normal in $G$. Every @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality contained in $H$ lies in every one of these conjugates, making the core the largest normal subgroup contained in $H$.

Dummit and Foote, §4.2, pp. 118–120.

---

For another perspective of the core, let $H\subg G$.  Let $G$ act on $G/H$ by left multiplication.  This induces a homomorphism
$$
\phi:G\to S_{G/H}.
$$

For some $g\in G$, $g\in \ker\phi$ iff
$$
\forall x\in G, \phi(g) xH = gxH = xH.
$$
That is
$$
\forall x\in G, x^{-1}gx\in H
$$
and equivalently
$$
\forall x\in G, g\in x^{-1}Hx.
$$
Therefore
$$
\forall k\in G, k\in \ker\phi \iff k \in \operatorname{core}_G(H) = \bigcap_{g\in G} gHg^{-1}.
$$

Note that $\ker\phi \subseteq H$ from this formula by oberving $H$ is a term in the itersection (with $g=1$).
