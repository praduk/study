**1. Assume simplicity and count elements of order 19.** In a @[simple group]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series of order 380, neither Sylow subgroup for $p=5,19$ can be normal, since both are proper and nontrivial. By the @[Sylow normality criterion]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal, neither count is one. The @[Sylow counts]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow give $n_{19}\mid20$ and $n_{19}\equiv1\pmod{19}$, so $n_{19}=20$.

**2. Count elements of order five.** We have $n_5\mid76$ and $n_5\equiv1\pmod5$. The divisors of 76 are $1,2,4,19,38,76$, so $n_5=76$.

**3. Check for overlap.** Distinct prime-order subgroups intersect trivially by @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. Every nonidentity member has the corresponding prime order. Therefore $G$ has at least $20(19-1)+76(5-1)=664$ nonidentity elements. This exceeds $380$ and contradicts simplicity.
