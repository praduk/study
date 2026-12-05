**Strategy.** Build a polynomial taking the same nonzero value on every element of the finite field.

**Construct the polynomial.** True. By @[Algebraic closure]cu:algebra:final-exam-prep:ring-theory:s9-5:df:algebraic-closure, every nonconstant polynomial over an algebraically closed field has a root in it. For a putative finite algebraically closed field $F$, form $f(T)=1+\prod_{a\in F}(T-a)$. This monic polynomial has positive degree, yet $f(b)=1\ne0$ for each $b\in F$.

**Conclude.** This contradicts the definition. The argument only uses polynomial evaluation (@[Evaluation homomorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:evaluation-homomorphism) and that a field has $1\ne0$ (@[the field definition]cu:algebra:final-exam-prep:ring-theory:s7-1:df:field).
