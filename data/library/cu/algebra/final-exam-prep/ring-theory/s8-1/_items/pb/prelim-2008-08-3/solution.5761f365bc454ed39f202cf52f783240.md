**Strategy.** Factor out the full power of the chosen prime in each numerator; the residual fraction is a unit.

**(a)** Denominators prime to $p$ include $1$ and are closed under products. The sums, negatives and products of the allowed fractions therefore remain in $A$, and $0,1$ belong. A subring of $\Q$ has no zero divisors. See @[the domain axioms]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings and @cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-def.

**(b)** For $\alpha=a/b\ne0$, remove the largest power of $p$ dividing $a$ to write $a=p^ea'$ with $p\nmid a'$. Then $u=a'/b$ is invertible because $b/a'\in A$. Conversely every unit has numerator prime to $p$: if $(a/b)(c/d)=1$ then $ac=bd$ and $p\nmid bd$. Thus the exponent in $up^e$ is forced by cross-multiplying two such expressions and counting factors of $p$; then cancellation forces $u$. See @[the unit definition]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit.

**(c)** Define $\nu(0)=0$ and $\nu(up^e)=e$ on nonzero inputs. For a dividend $up^e$ and divisor $vp^f$, if $e\ge f$ the quotient is $(u/v)p^{e-f}\in A$ with zero remainder. If $e<f$, use quotient zero and remainder $up^e$, whose value is smaller. A zero dividend also has zero remainder. This is the division condition of @cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.

**Definitions and results used** · @[Divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility
