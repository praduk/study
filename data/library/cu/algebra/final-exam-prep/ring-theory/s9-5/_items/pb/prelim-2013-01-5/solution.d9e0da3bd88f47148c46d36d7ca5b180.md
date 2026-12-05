**Strategy.** Write each nonzero residue as a power of a generator, then count solutions of the resulting linear congruence.

**Convert to exponents.** Zero is not a root. By @[cyclicity of finite multiplicative groups]cu:algebra:final-exam-prep:ring-theory:s9-5:th:finite-field-units choose a generator $g$ of $\F_{67}^\times$, of order $66$. By @[cyclic exponent arithmetic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents, $g^k$ is a root if and only if $66\mid2013k$.

**Count admissible residues.** Now $66=2\cdot3\cdot11$ and $2013=3\cdot11\cdot61$, so @[integer prime factorization]cu:algebra:final-exam-prep:th:prime-factorization makes this equivalent to $2\mid k$. Among $0\le k<66$ there are **33** even exponents. More generally the same divisibility count gives $\gcd(n,q-1)$ roots of $x^n-1$ in $\F_q$ for $n\ge1$.
