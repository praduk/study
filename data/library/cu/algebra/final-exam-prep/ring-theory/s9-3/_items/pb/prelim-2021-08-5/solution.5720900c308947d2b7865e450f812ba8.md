**Strategy.** Apply the degree-counting identity for monic irreducibles at the divisors of six.

**Count the lower degrees.** Let $N_d$ count monic irreducibles of degree $d$ over $\F_7$. The @[monic factorization count]cu:algebra:final-exam-prep:ring-theory:s9-3:rk:monic-count gives $7^m=\sum_{d\mid m}dN_d$. At $m=1,2,3$ this yields $N_1=7$, $2N_2=7^2-7$, and $3N_3=7^3-7$.

**Isolate degree six.** At $m=6$ the divisors are $1,2,3,6$, so

$$
6N_6=7^6-7-(7^2-7)-(7^3-7)=117264.
$$

There are $19544$ such polynomials. The use of monic factors removes all ambiguity from nonzero constant multiples.
