**Strategy.** Expand the three symmetric sums in the proposed roots and express them in the original four roots.

**Compute the first two symmetric sums.** Let $e_i$ denote the @[elementary symmetric sums]cu:algebra:final-exam-prep:ring-theory:s9-1:rk:symmetric-expansion in the four roots. Summing the $s_i$ lists the six pair products once, hence $\sum s_i=e_2$. For $\sum_{i<j}s_is_j$ the twelve terms have shape $r_a^2r_b r_c$ with distinct $a,b,c$. The product $e_1e_3$ contains these twelve terms and four copies of $e_4$, so the sum is $e_1e_3-4e_4$.

**Compute the product.** For $s_1s_2s_3$ the eight terms are of two kinds: four squared triple products and four terms $e_4r_i^2$. Squaring $e_3$ gives the four squared triples plus $2e_4e_2$, while $\sum r_i^2=e_1^2-2e_2$. Consequently the product is $e_3^2+e_4e_1^2-4e_4e_2$. Now substitute $(e_1,e_2,e_3,e_4)=(-A,B,-C,D)$. The cubic is

$$
g(x)=x^3-Bx^2+(AC-4D)x+(4BD-A^2D-C^2),
$$

whose coefficients belong to $\Q$.
