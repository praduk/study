### The stated hypotheses allow equal primes

Choose $p=q=2$. Both congruence restrictions hold because $2\equiv0\pmod2$. Yet $C_4$ and $C_2\times C_2$ both have order four. The former has a generator of order four. In the latter, squaring either coordinate always gives the identity, so every element has order at most two. An @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism preserves @[element orders]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order. Hence the uniqueness claim as stated is false.

### With distinct primes the cyclic group is the unique type

Suppose now that $p\ne q$. By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow, the number $n_p$ divides $q$ and is one modulo $p$. Its only candidates are $1$ and $q$, and the hypothesis excludes $q$. Thus $n_p=1$. Likewise $n_q\mid p$ and $n_q\equiv1\pmod q$. The two candidates are $1,p$, and the separate assumption $p\not\equiv1\pmod q$ excludes $p$, so $n_q=1$. Denote the two @[normal]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal @[Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language by $P,Q$.

Their intersection has order dividing both primes by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange, so it is trivial. For $a\in P,b\in Q$, the element $aba^{-1}b^{-1}$ belongs to $Q$ because $aba^{-1}\in Q$, and belongs to $P$ because $ba^{-1}b^{-1}\in P$. Thus $aba^{-1}b^{-1}=1$ and $a,b$ commute.

Take nonidentity elements $a,b$. They have orders $p,q$ by the @[prime-order group theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. Since they commute, $(ab)^k=1$ implies $a^k=b^{-k}\in P\cap Q$, so both powers are one. The least positive $k$ divisible by both distinct primes is $pq$, and $(ab)^{pq}=1$. Thus $ab$ generates all of $G$. This proves uniqueness under the additional distinctness assumption, with $C_{pq}$ realizing the type.
