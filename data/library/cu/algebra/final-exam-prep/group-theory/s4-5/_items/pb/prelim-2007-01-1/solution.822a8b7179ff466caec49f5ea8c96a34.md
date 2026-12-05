**1. Build a Sylow subgroup of $S_4$.** Number the vertices of a square in cyclic order. Put $r=(1234)$ and $s=(13)$. By the @[dihedral normal forms]cu:algebra:final-exam-prep:group-theory:s1-2:th:dihedral-form, the elements of $P=\langle r,s\rangle$ are

$$
\begin{aligned}
&1,\ (1234),\ (13)(24),\ (1432),\\
&(13),\ (12)(34),\ (24),\ (14)(23).
\end{aligned}
$$

There are eight elements, the full power of two dividing $4!$.

**2. Transfer the list to $A_7$.** For each even permutation in the list, take the same permutation fixing $5,6,7$. For each odd one, multiply it by $(56)$. This rule is a homomorphism by the @[sign homomorphism]cu:algebra:final-exam-prep:group-theory:s3-5:th:sign-map. It agrees with $\sigma$ on the adjacent transpositions, hence everywhere by @[agreement on generators]cu:algebra:final-exam-prep:group-theory:s1-6:th:homomorphism-generators. Injectivity gives $|\sigma(P)|=8$, the full power of two in $7!/2$. Thus $\sigma(P)$ is a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of $A_7$.

**3. Prove that every element of type $(4,2,1)$ occurs just once.** Fix such an element $x$. Its order is four by @[element orders in a cycle decomposition]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-order, so @[Sylow containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment gives a Sylow subgroup $T$ containing it. Inside $T$, $\langle x\rangle$ has index two and is normal by the theorem on @[index-two subgroups]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-two. Consequently $T\le N_{A_7}(\langle x\rangle)$.

For $g$ commuting with $x$, the identity $g(x^j a)=x^j g(a)$ sends the orbit of each letter $a$ bijectively to the orbit of $g(a)$. The cycle lengths $4,2,1$ differ, so $g$ preserves each support. On each nontrivial cycle its value at one letter determines a power of that cycle. Hence $|C_{S_7}(x)|=4\cdot2=8$. The two-cycle is odd and lies in this centralizer, so its sign kernel $C_{A_7}(x)$ has size four. The @[conjugation action]cu:algebra:final-exam-prep:group-theory:s4-4:th:automorphism-action of the normalizer on $\langle x\rangle$ has this @[centralizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:central-normal as kernel, and can send $x$ only to $x$ or $x^{-1}$. The @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso bounds the normalizer's order by $4\cdot2=8$. Thus $T=N_{A_7}(\langle x\rangle)$, the only possible $T$.

**4. Count incidences.** Pick the four letters, their four-cycle, then two of the three remaining letters. The @[subset count]cu:algebra:final-exam-prep:th:binomial-coefficients and @[product rule]cu:algebra:final-exam-prep:th:counting-product give $\binom74\,3!\binom32=630$ elements of this type. In $\sigma(P)$ exactly the two four-cycles acquire $(56)$, so it contains two such elements. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy, every Sylow subgroup contains two. Step 3 shows the count has no overlap. Thus $n_2=630/2=315$, and the @[Sylow counts]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow give $|N_{A_7}(T)|=(7!/2)/315=8=|T|$. Therefore each $T$ is self-normalizing.
