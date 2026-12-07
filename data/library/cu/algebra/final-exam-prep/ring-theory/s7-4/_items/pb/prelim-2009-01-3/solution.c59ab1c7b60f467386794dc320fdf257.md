### Why properness is needed

Take $I=R$. If $R=I_1\cap I_2$, both @[ideals]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal contain $R$ and must equal $R$, so (a) holds. Condition (b) holds because every element is already in $R$. Yet a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal is required to be proper. Hence the unrestricted equivalence fails. Assume for the rest of the proof that $I$ is proper.

### A prime ideal satisfies (a) and (b)

Suppose $I$ is prime and $I=I_1\cap I_2$. If both ideals were strictly larger than $I$, we could choose $x\in I_1\setminus I$ and $y\in I_2\setminus I$. Then $xy\in I_1$ because $x\in I_1$, and $xy\in I_2$ because $y\in I_2$. Thus $xy\in I$, although neither factor belongs to $I$. This contradicts primality and proves (a).

For (b), suppose $a^n\in I$. If $n>1$, apply primality to $a\cdot a^{n-1}$. Either $a\in I$ already or $a^{n-1}\in I$. Each repetition lowers the exponent by one, so we reach $a\in I$ in finitely many steps. This is the @[radical property]cu:algebra:final-exam-prep:ring-theory:s7-4:df:radical-terms.

### Recover primality from (a) and (b)

Suppose $ab\in I$. Enlarge $I$ in two ways, setting $J=I+(a)$ and $K=I+(b)$. The aim is to use (a): if $J\cap K=I$, then $J=I$ or $K=I$, and hence $a\in I$ or $b\in I$.

Both $J$ and $K$ contain $I$, so $I\subseteq J\cap K$. To prove the reverse inclusion, observe that $JK\subseteq I$. In the @[product of the ideals]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal-operations, any term involving a member of $I$ belongs to $I$ by absorption. The remaining products come from $(a)(b)$ and are in $(ab)\subseteq I$ because $ab\in I$.

Even without an identity this product containment holds. A member of $(a)$ is $ma+ra$ with $m\in\Z$, $r\in R$ (integer multiples are repeated addition and subtraction). Multiplying it by $nb+tb\in(b)$ gives $mn(ab)+mt(ab)+nr(ab)+rt(ab)$, all in $I$ by additive closure and absorption.

For $z\in J\cap K$ we may take one copy of $z$ from $J$ and one from $K$, so $z^2\in JK\subseteq I$. Applying (b) with exponent two gives $z\in I$. This establishes the required intersection equality, and (a) now gives the prime ideal condition.
