**Strategy.** Minimize the number of irreducible factors in a nonzero ideal and test the chosen element against every other element.

**Minimize the factor count.** In a nonzero ideal $I$, choose a nonzero element $a$ minimizing its number of irreducible factors counted with multiplicity. This count is well-defined by @[the definition of a UFD]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition; units have count zero.

**Test the chosen generator.** For any $b\in I$, write $(a,b)=(d)$ by hypothesis. Then $d\in I$ and $d\mid a$. A proper divisor would have fewer irreducible factors, so $d$ is associate to $a$.

Consequently $b\in(d)=(a)$, and $I=(a)$. The zero ideal is $(0)$. This is exactly the definition @cu:algebra:final-exam-prep:ring-theory:s8-2:df:pid-dh. See also @cu:algebra:final-exam-prep:ring-theory:s8-1:th:gcd-ideals.

**Definitions and results used** · @[Bézout domain]cu:algebra:final-exam-prep:ring-theory:s8-2:df:bezout-domain
