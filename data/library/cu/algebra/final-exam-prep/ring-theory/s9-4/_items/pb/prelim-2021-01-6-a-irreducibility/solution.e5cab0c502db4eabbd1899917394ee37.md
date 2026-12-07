### Apply Eisenstein at two

The polynomial $f(x)=x^4-2$ is monic with integer coefficients. For @[Eisenstein's criterion]cu:algebra:final-exam-prep:ring-theory:s9-4:th:eisenstein we need a prime dividing every coefficient below the leading one, with its square failing to divide the constant term. The prime $2$ works: it does not divide the leading $1$, it divides the three intermediate zeros and the constant $-2$, and $4$ does not divide $-2$. Therefore $x^4-2$ is irreducible over $\Q$.

### Why the constant term rules out a factorization

In this example we can see the criterion directly. By @[Gauss's lemma]cu:algebra:final-exam-prep:ring-theory:s9-3:th:primitive-irreducibility, a factorization over $\Q$ would give two monic integer factors of positive degree. Reducing their coefficients modulo two preserves their degrees and turns their product into $x^4$. By @[unique factorization in the polynomial ring]cu:algebra:final-exam-prep:ring-theory:s9-2:th:polynomial-field-euclidean $\F_2[x]$, each reduced factor must be a positive power of $x$. Both original factors would therefore have even constant term. The constant term of their product would be divisible by four, contradicting $f(0)=-2$.
