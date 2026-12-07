### Check whether the zero homomorphism is allowed

Under the book's @[homomorphism convention]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals, a ring map need not send $1$ to $1$. Taken literally with that convention, the assertion is false: the zero map $\Z\to\Z$ is not @[injective]cu:algebra:final-exam-prep:df:injective-map. Its @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings is a @[PID]cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh, and its codomain contains no @[subfield]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subfields-extensions. Indeed, a subfield in $\Z$ would have a nonzero identity $e$ satisfying $e^2=e$. The equality $e(e-1)=0$ in $\Z$ forces $e=1$. That subfield would then contain $2=1+1$ and an integer inverse for $2$, which is impossible.

### Prove the assertion for every nonzero homomorphism

Suppose $\varphi$ is nonzero, as is automatic for a unital map to a domain. Put $P=\ker\varphi$. This @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal is proper because $\varphi$ does not kill every element. If $ab\in P$, then $\varphi(a)\varphi(b)=0$ in the domain $S$. One factor must be zero, so $a\in P$ or $b\in P$. Thus $P$ is @[prime]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal.

If $P$ were nonzero, it would be @[maximal in the PID]cu:algebra:final-exam-prep:ring-theory:s8-2:th:pid-maximal.

To check maximality directly, write $P=(p)$ and take any ideal $(d)$ containing $P$. Then $p=dc$. Primality puts $d$ or $c$ in $(p)$. If $d=ph$ then $d\in P$ already, so $(d)=P$. If $c=ph$, then $p=dph$. Cancellation of $p\ne0$ gives $1=dh$, so $(d)=R$. These exhaust the larger ideals since $R$ is a PID.

Its quotient $R/P$ would be a @[field]cu:algebra:final-exam-prep:ring-theory:s7-4:th:maximal-quotient-field. The @[first isomorphism theorem]cu:algebra:final-exam-prep:ring-theory:s7-3:th:ring-first-iso identifies that quotient with the @[subring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subring $\varphi(R)$ of $S$. Its identity $\varphi(1)$ is nonzero, since $\varphi(1)=0$ would force $\varphi(r)=\varphi(1)\varphi(r)=0$ for every $r$. As a nonzero @[idempotent]cu:algebra:final-exam-prep:ring-theory:s7-1:df:idempotent in a domain, $\varphi(1)$ equals $1_S$. Thus $\varphi(R)$ would be a subfield of $S$, contradicting the hypothesis.

Hence $P=(0)$. If $\varphi(a)=\varphi(b)$ then $a-b\in P$, so $a=b$. This proves injectivity for the nonzero case.
