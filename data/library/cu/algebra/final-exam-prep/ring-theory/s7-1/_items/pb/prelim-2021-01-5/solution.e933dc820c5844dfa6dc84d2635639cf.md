### Count how many elements give the same nonzero square

Write $q=|F|$. Start with the $q-1$ nonzero elements. If $x$ and $y$ give the same square, then

$$
x^2=y^2
\quad\Longleftrightarrow\quad
(x-y)(x+y)=0
\quad\Longleftrightarrow\quad
y=x\ \text{or}\ y=-x.
$$

The final equivalence uses the fact that a @[field has no zero divisors]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. Both possibilities really do give the same square. Moreover, $x$ and $-x$ are distinct for $x\ne0$, since $x=-x$ would give $2x=0$ and $2\ne0$ in @[odd characteristic]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-characteristic.

For example, in $\F_7$ the pairs are $\{1,6\},\{2,5\},\{3,4\}$. Their squares are $1,4,2$ respectively. This illustrates why six nonzero inputs give three different nonzero squares.

### Include the square of zero

The nonzero elements therefore fall into pairs $\{x,-x\}$, one pair for each nonzero square. That gives $(q-1)/2$ different nonzero squares. Only zero squares to zero, so including it gives

$$
\boxed{1+\frac{q-1}{2}=\frac{q+1}{2}}.
$$
