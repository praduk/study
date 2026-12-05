**Strategy.** Lift a copy of each lattice basis vector through the surjection. A nonzero kernel vector would give too many independent vectors after clearing denominators.

1. **Lift the lattice basis.** The only type is $\Z^n$, which works with identity maps. To force this, use that $\alpha$ is onto to choose $v_i\in\Z^n$ with $\alpha(v_i)=\beta(e_i)$ for each @[standard basis vector]cu:algebra:final-exam-prep:group-theory:s5-2:df:free-abelian-rank (@[Free abelian group of finite rank]cu:algebra:final-exam-prep:group-theory:s5-2:df:free-abelian-rank).

2. **Introduce a hypothetical kernel vector.** Suppose $0\ne w\in\ker\alpha$. The $n+1$ vectors $v_1,\ldots,v_n,w$ in $\Q^n$ satisfy a nontrivial rational linear relation; clearing denominators gives an integral one (@cu:algebra:final-exam-prep:group-theory:s4-4:rk:finite-basis-tools).

3. **Test the relation under the map.** Apply $\alpha$ to $\sum_i a_iv_i+bw=0$. This gives $\beta(\sum_i a_i e_i)=0$, whence every $a_i=0$ by injectivity. Then $bw=0$ implies $b=0$ since $w$ has a nonzero integer coordinate.

4. **Conclude the classification.** This contradicts a nontrivial relation, so $\alpha$ is injective as well and @[the first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso gives the claim. For $n=0$ surjectivity already forces the trivial group.
