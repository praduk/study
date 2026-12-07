
Let $G$ be a @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group and let $\{N_i:i\in I\}$ be all @[subgroups]cu:algebra:final-exam-prep:group-theory:s2-1:df:subgroup for which the quotient $G/N_i$ is abelian. Prove that $G$ is abelian if and only if $\bigcap_{i\in I}N_i=\{1\}$.

# $\implies$
Because $G$ is abelian, $G/\set{1}$ is abelian, and so $\set{1}=N_i$ for some $i\in I$.  Therefore $\bigcap_{i\in I}N_i=\{1\}$: every $N_i$ contains $1$, and the intersection is contained in the member $\{1\}$.


# $\impliedby$
Suppose $\bigcap_{i\in I}N_i=\{1\}$.  In particular $[G,G]\subseteq N_i$ for each $i\in I$ because the commutator subgroup is the smallest @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality with abelian quotient. Indeed, the quotient map to $G/N_i$ sends $x^{-1}y^{-1}xy$ to the identity for every $x,y$, because the images of $x$ and $y$ commute. Its kernel $N_i$ therefore contains every commutator and the subgroup they generate.  Because the intersection is trivial, $[G,G]=\set{1}$.  But if $[G,G]=\set{1}$, then $G$ is abelian because $G\isoto G/[G,G]$.

$$
\blacksquare
$$

------

**Strategy.** Identify the intersection itself. The obstruction to commutativity is measured by the commutators killed by every abelian quotient.

1. **Find a common subgroup.** Each $N_i$ is normal because $G/N_i$ is a quotient group by @[the coset multiplication law]cu:algebra:final-exam-prep:group-theory:s3-1:th:quotient-law. Since the quotient is abelian, @[the abelian quotient criterion]cu:algebra:final-exam-prep:group-theory:s3-1:th:abelianization gives $[G,G]\le N_i$ for every $i$. Hence $[G,G]\subseteq\bigcap_iN_i$.
2. **Get equality.** The @[commutator subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:derived-subgroup is normal and its own quotient is abelian by @[the abelian quotient criterion]cu:algebra:final-exam-prep:group-theory:s3-1:th:abelianization. Thus $[G,G]$ occurs among the $N_i$. The intersection is contained in this particular member, proving $\bigcap_iN_i=[G,G]$.
3. **Translate back to the group law.** By @[the commutator formula]cu:algebra:final-exam-prep:group-theory:s3-1:df:commutator, $[x,y]=1$ exactly when $xy=yx$. Therefore $[G,G]=1$ exactly when every pair commutes, the definition of @[abelian group]cu:algebra:final-exam-prep:group-theory:s1-1:df:abelian-group. Combining this equivalence with step 2 proves both directions.
