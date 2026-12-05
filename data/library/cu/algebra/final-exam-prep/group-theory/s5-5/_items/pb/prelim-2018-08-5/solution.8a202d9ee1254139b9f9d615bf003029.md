**Strategy.** Translate a cyclic action into exponent arithmetic modulo $p^2$. A change of generator of the acting factor identifies the equivalent nontrivial actions.

1. **Encode the action by a unit.** Let $a,b$ generate the normal and acting copies. The action is fixed by $bab^{-1}=a^u$, where $u$ is a unit mod $p^2$ and $u^{p^2}=1\bmod p^2$ (@[semidirect products]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, @cu:algebra:final-exam-prep:group-theory:s4-4:th:cyclic-aut).

2. **Determine the allowable exponents.** Reducing mod $p$ shows the order of the residue divides both $p^2$ and $p-1$ (@[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange), so $u=1+kp\bmod p^2$. Conversely $(1+kp)^p=1\bmod p^2$, so every such action occurs.

3. **Change the acting generator.** For $k=0$ the result is $C_{p^2}\times C_{p^2}$. For $k\ne0\bmod p$, choose $j$ with $jk=1\bmod p$. Since $p\nmid j$, $b^j$ generates the acting factor by @[orders of powers]cu:algebra:final-exam-prep:group-theory:s2-3:th:power-orders, and its action is $a\mapsto a^{(1+kp)^j}=a^{1+p}$ modulo $p^2$ in the exponent.

4. **Distinguish the remaining groups.** By @[the internal semidirect product theorem]cu:algebra:final-exam-prep:group-theory:s5-5:th:split the action determines the semidirect product, so all nontrivial cases are isomorphic. The representative with $bab^{-1}=a^{1+p}$ is nonabelian, distinguishing the two types.
