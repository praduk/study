### Express the coefficients in terms of the four original roots

By @[Vieta's formulas]cu:algebra:final-exam-prep:ring-theory:s9-1:rk:symmetric-expansion, the @[elementary symmetric sums]cu:algebra:final-exam-prep:ring-theory:s9-1:df:elementary-symmetric $e_1,e_2,e_3,e_4$ in $r_1,\ldots,r_4$ are $-A,B,-C,D$. For example, $e_2$ is the sum of all six pair products and $e_4=r_1r_2r_3r_4$. We can prove rationality by expressing the coefficients of $g$ in these four known numbers. Expanding the three factors gives

$$
g(x)=x^3-(s_1+s_2+s_3)x^2+(s_1s_2+s_1s_3+s_2s_3)x-s_1s_2s_3.
$$

Adding the three $s_i$ lists every pair product once, so $s_1+s_2+s_3=e_2$. For the next coefficient, consider a term such as $(r_1r_2)(r_1r_3)=r_1^2r_2r_3$ in $s_1s_2$. Each term in the pairwise sum has one repeated index and two other indices. All twelve possibilities occur once, because two pairs sharing an index always come from different $s_i$. These same twelve terms occur in $e_1e_3$. The extra terms in $e_1e_3$ arise when the index from $e_1$ is absent from the triple. There are four such terms, each equal to $e_4$. Hence the pairwise sum is $e_1e_3-4e_4$.

### Compute the constant coefficient

In $s_1s_2s_3$ we choose one pair from each of three parentheses. Four choices use all three pairs containing one fixed index, giving $e_4r_i^2$ for $i=1,2,3,4$. The other four use the three pairs among a triple of indices, giving the square of that triple product. To add the latter terms, square $e_3$. Each cross product of two different triples is $e_4$ times the pair they share. The cross terms in the square therefore sum to $2e_4e_2$.

For instance the two triples $r_1r_2r_3$ and $r_1r_2r_4$ contribute $(r_1r_2)e_4$ twice in the square. Each of the six shared pairs contributes twice in exactly this way. Subtracting those cross terms from $e_3^2$ leaves the four squared triple products.

Using also $\sum_i r_i^2=e_1^2-2e_2$, we get

$$
s_1s_2s_3=e_4(e_1^2-2e_2)+(e_3^2-2e_4e_2).
$$

Combining the two occurrences of $-2e_2e_4$ gives $s_1s_2s_3=e_1^2e_4+e_3^2-4e_2e_4$. The constant term of $g$ is its negative, so it is $-(-A)^2D-(-C)^2+4BD$. The coefficient of $x$ is $(-A)(-C)-4D$.

Substituting the values of the $e_i$ now gives

$$
\boxed{g(x)=x^3-Bx^2+(AC-4D)x+4BD-A^2D-C^2.}
$$

Each coefficient is rational. The expansion counts indexed terms, so it also applies when some @[root]cu:algebra:final-exam-prep:ring-theory:s7-2:df:polynomial-degree values coincide.
