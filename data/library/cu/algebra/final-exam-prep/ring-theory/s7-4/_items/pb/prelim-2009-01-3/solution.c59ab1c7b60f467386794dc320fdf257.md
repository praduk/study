**Strategy.** Check properness, then use intersections to pass between primality and the two proposed conditions.

**Prove necessity.** The properness condition is necessary: $I=R$ always satisfies (a) and (b) but is not prime by @[the prime ideal definition]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal. Suppose henceforth $I$ is proper. If $I$ is prime, (b) follows by repeated application of primality to $a^n$. For @[irreducibility]cu:algebra:final-exam-prep:ring-theory:s7-4:df:irreducible-ideal, if both $I_j$ strictly contain $I$, choose $x\in I_1\setminus I$ and $y\in I_2\setminus I$. Then $xy\in I_1\cap I_2=I$, contradicting primality. This proves (a). See @[ideal sums and products]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations and @cu:algebra:final-exam-prep:ring-theory:s7-4:df:radical-terms.

**Recover primality.** Conversely suppose (a),(b), and take $ab\in I$. Set $J=I+(a)$ and $K=I+(b)$. The product ideal $JK$ is contained in $I$, since all its generating products contain a factor from $I$ or are multiples of $ab$. For $z\in J\cap K$, we have $z^2\in JK\subseteq I$, whence $z\in I$ by (b).

Thus $J\cap K=I$. By (a) one of $J,K$ is $I$, giving $a\in I$ or $b\in I$. This proves primality.
