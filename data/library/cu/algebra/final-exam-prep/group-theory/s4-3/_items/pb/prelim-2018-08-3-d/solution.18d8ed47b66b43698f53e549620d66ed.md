### Which transpositions can we obtain by conjugation?

Use the given $5$-cycle $r$ to label the five letters by $0,1,2,3,4$ modulo five, so $r$ sends $i$ to $i+1$. Write the given @[transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation as $(a\,b)$ and put $d=b-a\pmod5$. Since $a\ne b$, $d$ is nonzero. By @[conjugation of cycles]cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes, $G$ contains

$$
r^k(a\,b)r^{-k}=(a+k\ \ b+k)
$$

for every $k$. In particular, setting $k=jd$ supplies the swap of $a+jd$ with $a+(j+1)d$.

The five letters $a,a+d,a+2d,a+3d,a+4d$ are distinct. To see this, equality between positions $i$ and $j$ would give $(i-j)d=0\bmod5$, hence $5\mid i-j$ since $5$ is prime and $5\nmid d$. Thus in this ordering $G$ contains the swaps between every two consecutive letters.

### Why consecutive swaps give all of $S_5$

Fix a starting letter in this list. If we already have the swap $(u\,v)$ from it to a later letter, and $w$ is the next letter, conjugating $(u\,v)$ by the available swap $(v\,w)$ gives $(u\,w)$. Starting with neighboring letters and repeating therefore supplies the swap of any two letters in the list. Consequently $G$ contains every transposition of $S_5$.

For instance, in the ordering above the first two neighboring swaps $(a\ \ a+d)$ and $(a+d\ \ a+2d)$ give $(a\ \ a+2d)$ by this conjugation. Each further neighboring swap extends the distance by one.

Every permutation is a @[product of transpositions]cu:algebra:final-exam-prep:group-theory:s3-5:th:transposition-factorization, so $S_5\le G$. The given action on the roots already identifies $G$ with a subgroup of $S_5$. Thus the subgroup is all of $S_5$, giving the required @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism.
