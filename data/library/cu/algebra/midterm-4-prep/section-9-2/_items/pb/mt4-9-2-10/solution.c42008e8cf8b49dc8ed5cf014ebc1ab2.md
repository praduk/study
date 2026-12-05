**Strategy.** Run the Euclidean algorithm forward to find the monic gcd. Then read the remainder equations backward to express the gcd as $Aa+Bb$.

**1. Find the last nonzero remainder.** Use @[polynomial division]cu:algebra:midterm-4-prep:section-9-2:th:mt4-division-polynomials and set $q=x^2-4x+15$, $c=10x^2+9x-19$. With denominators cleared, the successive divisions give

$$
\begin{aligned}
b&=qa-5c,\\
100a&=(10x+31)c+11(x-1),\\
c&=(10x+19)(x-1).
\end{aligned}
$$

The last line has zero remainder. The preceding remainder is a nonzero rational multiple of $x-1$. Since nonzero rational constants are @[units]cu:algebra:midterm-4-prep:section-9-1:th:mt4-polynomial-domains, the rescalings preserve divisibility. By the @[Euclidean algorithm]cu:algebra:midterm-4-prep:section-8-1:th:mt4-euclidean-gcd, the @[monic]cu:algebra:midterm-4-prep:section-7-2:df:mt4-polynomial-ring gcd is $x-1$.

**2. Recover the Bézout coefficients.** Solve the first line for $5c=qa-b$. Multiply the second line by $5$ and substitute to obtain

$$
55(x-1)=500a-(10x+31)(qa-b).
$$

Collect the coefficients of $a$ and $b$, expand $q$, and divide by $55$. This gives $Aa+Bb=x-1$ with

$$
\begin{aligned}
A&=\frac{-10x^3+9x^2-26x+35}{55},\\
B&=\frac{10x+31}{55}.
\end{aligned}
$$

**Check.** The two identities $a=(x-1)(x+2)(x+3)$ and $b=qa-5(10x+19)(x-1)$ show directly that $x-1$ divides both inputs. Conversely, every common divisor divides $Aa+Bb=x-1$, as required by the @[definition of gcd]cu:algebra:final-exam-prep:ring-theory:s8-1:df:euclidean-data.
