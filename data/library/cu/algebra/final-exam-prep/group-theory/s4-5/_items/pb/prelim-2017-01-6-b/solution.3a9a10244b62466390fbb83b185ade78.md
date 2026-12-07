### (b) The Sylow subgroups for the supplied splitting field

We are given $G=\langle s\rangle$ @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic of order $12$. The factorization $12=2^2\cdot3$ tells us that a @[Sylow 2-subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language must have order four, and a Sylow $3$-subgroup must have order three.

To find the one of order four, take every third power of $s$. The elements are

$$
\langle s^3\rangle=\{1,s^3,s^6,s^9\}.
$$

They are distinct because their exponents differ modulo $12$. The fourth power of $s^3$ returns to $1$. Likewise taking every fourth power yields

$$
\langle s^4\rangle=\{1,s^4,s^8\}.
$$

These computations also follow from the @[order-of-a-power formula]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders. Each displayed subgroup is cyclic because we have exhibited its generator. Their @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism types are therefore $C_4$ and $C_3$, respectively. A @[cyclic group has a unique subgroup of each divisor order]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups, so these are all the Sylow subgroups.

### Why the choice in (a) matters

The abstract order of the group alone does not determine these isomorphism types. For instance, $C_2\times C_2\times C_3$ also has order twelve and normal Sylow subgroups, but its Sylow $2$-subgroup is $C_2\times C_2$.
