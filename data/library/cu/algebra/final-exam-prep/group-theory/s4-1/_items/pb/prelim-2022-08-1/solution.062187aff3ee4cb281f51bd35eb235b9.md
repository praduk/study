### Which orbits contribute modulo $p$?

Interpret the numerical congruence for a finite set $X$, so that both sides are integers. Write $|G|=p^a$. For $x\in X$, @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|\Orb_G(x)|=[G:\Stab_G(x)]$. Hence $|\Orb_G(x)|$ divides $p^a$. Consequently each @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit size is a power of $p$ and so is either $1$ or a multiple of $p$.

An orbit has size $1$ exactly when $\Orb_G(x)=\{x\}$, which means $gx=x$ for every $g\in G$. Thus each singleton orbit contributes exactly one point to the @[fixed-point set]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set $X^G$.

### Sum over the orbit partition

Choose one representative $x_i$ of each orbit with more than one element. Since @[orbits partition the set]cu:algebra:final-exam-prep:group-theory:s4-1:th:orbit-partition, counting all elements gives

$$
|X|=|X^G|+\sum_i |\Orb_G(x_i)|.
$$

Here the index $i$ runs over the nonsingleton orbits, once per orbit. Every summand after $|X^G|$ is divisible by $p$. Subtracting $|X^G|$ therefore proves $|X^G|\equiv |X|\pmod p$. For infinite $X$, the @[cardinality]cu:algebra:final-exam-prep:df:set-notation in the question need not be an integer, so the stated integer congruence requires the finiteness assumption.
