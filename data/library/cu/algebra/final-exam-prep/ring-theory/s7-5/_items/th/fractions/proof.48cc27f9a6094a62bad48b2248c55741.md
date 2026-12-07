**Identify equal fractions.** On the pairs of the @[fraction construction]cu:algebra:final-exam-prep:ring-theory:s7-5:df:fraction-def, identify $(a,d)$ and $(b,e)$ if $ae=bd$. For transitivity, $ae=bd$ and $bh=ce$ give $e(ah-dc)=0$, and @[cancellation]cu:algebra:final-exam-prep:ring-theory:s7-1:th:cancel-finite gives $ah=dc$. Reflexivity and symmetry are immediate.

**Define the operations.** Define sum $(ae+bd)/(de)$ and product $ab/(de)$. Cross multiplication verifies invariance: if $ad'=a'd$, $be'=b'e$, then $(ae+bd)d'e'=(a'e'+b'd')de$ and $abd'e'=a'b'de$. With a common denominator the additive laws and distributivity follow from $R$; multiplication is associative and commutative by its numerator and denominator formulas.

Zero is $0/d$, negatives negate numerators, and $d/d$ is the same identity for every denominator.

**Embed the @[ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-axioms and invert denominators.** Fix $t\in D$. The map $r\mapsto rt/t$ preserves both operations and is @[injective]cu:algebra:final-exam-prep:df:injective-map since $t^2$ cancels. The image of $d$ has inverse $t/(td)$. These formulas also work when $R$ has no $1$.

**Extend the @[embedding]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals.** The only possible extension sends $a/d$ to $f(a)f(d)^{-1}$: an extension sends the identity to $1_S$ because it fixes a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit $f(d)$ in $S$. Cross multiplication verifies the formula and injectivity follows from that of $f$.

**Specialize to a @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings.** With all nonzero denominators, any nonzero fraction $a/d$ has inverse $d/a$. Its image in a @[field]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field consists precisely of ratios of elements of the embedded domain, so is its smallest containing @[subfield]cu:algebra:final-exam-prep:ring-theory:s7-1:df:subfields-extensions.
