**Choose a least positive combination.** Some combination is positive, since one of $a,b$ is nonzero and its sign can be changed. Let $d=au+bv$ be the smallest positive value.

**Show it divides each input.** Divide $a$ by $d$ using @[integer division]cu:algebra:final-exam-prep:th:division-with-remainder. The remainder $a-qd$ is another integer combination of $a,b$. A positive remainder would be smaller than $d$, so it is zero. The same argument applies to $b$.

**Identify the gcd.** Every common divisor of $a,b$ divides $au+bv=d$. This and the preceding step give the two @[gcd conditions]cu:algebra:final-exam-prep:df:integer-gcd.
