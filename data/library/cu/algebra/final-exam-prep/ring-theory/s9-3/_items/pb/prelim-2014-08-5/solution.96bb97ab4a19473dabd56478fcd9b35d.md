**Strategy.** Use unique monic factorization to count by degree and subtract contributions indexed by the proper divisors of six.

Count monic polynomials by unique factorization (@[unique factorization in polynomial rings]cu:algebra:final-exam-prep:ring-theory:s9-3:th:polynomial-ufd) using @cu:algebra:final-exam-prep:ring-theory:s9-3:rk:monic-count. Let $I_d$ count monic irreducibles of degree $d$. In the formal series ring $\Q[[t]]$ (@cu:algebra:final-exam-prep:ring-theory:s7-2:df:series-definitions), choosing the multiplicity of each irreducible gives

$$
\frac1{1-3t}=\sum_{n\ge0}3^nt^n=\prod_{d\ge1}(1-t^d)^{-I_d}.
$$

Only factors with $d\le n$ affect degree $n$. Differentiate formally, multiply by $t$, and divide by the series itself (its constant term is $1$). The product rule applied up to each finite degree gives

$$
\frac{3t}{1-3t}=\sum_{d\ge1}\frac{dI_dt^d}{1-t^d}.
$$

Thus $3^n=\sum_{d\mid n}dI_d$. For $n=1,2,3$ we obtain $I_1=3$, $2I_2=9-3=6$, and $3I_3=27-3=24$. Hence $6I_6=729-3-6-24=696$ and **$I_6=116$**. The proof uses only polynomial factorization and coefficient counting.

**Definitions and results used** · @[Polynomial rings over a field are Euclidean]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean
