### Choose a counterexample that cannot be enlarged

Call a @[proper ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal *good* if it satisfies the conclusion. In particular, any prime ideal $P$ is good: take the one-term list $P$, whose product is $P\subseteq P$.

Suppose some proper ideal fails. The @[ascending chain condition]cu:algebra:final-exam-prep:ring-theory:s7-4:rk:early-acc-ideals lets us choose a failing ideal $I$ that is maximal **among the failing ideals**. Otherwise, starting at one failure, we could repeatedly choose a strictly larger failure, producing an infinite strictly increasing chain. Our choice means that every strictly larger proper ideal is good.

### Split the failure into two larger proper ideals

Since $I$ fails, it cannot be prime. By the @[definition of primality]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, choose $a,b\notin I$ with $ab\in I$. Put $J=I+(a)$ and $K=I+(b)$. Each strictly contains $I$, since it contains respectively $a$ or $b$. But $JK\subseteq I$: expand a typical generating product

$$
(i+ra)(j+sb)=ij+isb+raj+rsab,
$$

where $i,j\in I$ and $r,s\in R$. The first three terms involve $i$ or $j$, and the fourth involves $ab\in I$. Finite sums stay in $I$ by the @[ideal product rule]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations.

Neither larger ideal is the whole @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms. For instance, if $J=R$, then $K=RK=JK\subseteq I$, contradicting $b\in K\setminus I$. Interchanging the two ideals proves that $K$ is proper as well.

### Combine the prime ideals from the two lists

Since $J$ and $K$ are good, there are primes $P_i$ above $J$ and $Q_j$ above $K$ with $\prod_iP_i\subseteq J$ and $\prod_jQ_j\subseteq K$. For any elements $u$ and $v$ of the first and second product ideals respectively, $u\in J$ and $v\in K$, hence $uv\in JK$. The same holds for finite sums of these products. Every prime on either list contains $I$. Moreover,

$$
\left(\prod_i P_i\right)\left(\prod_j Q_j\right)\subseteq JK\subseteq I.
$$

Thus concatenating the two nonempty lists gives precisely the list required for $I$. This contradicts its choice as a failure, proving the assertion.
