### (a) Number of orbits

Multiplying all coordinates by the inverse of the first gives

$$
h_1^{-1}\cdot(h_1,\ldots,h_k)
=(1,h_1^{-1}h_2,\ldots,h_1^{-1}h_k).
$$

Thus every @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit contains a tuple with first coordinate $1$. To check uniqueness, suppose $g\cdot(1,a_2,\ldots,a_k)=(1,b_2,\ldots,b_k)$. Comparison of first coordinates gives $g=1$, so the tuples agree in every coordinate.

The remaining $k-1$ coordinates are arbitrary. Hence there are $\boxed{|G|^{k-1}}$ orbits. For $k=1$, the single representative is $(1)$.

### (b) Cycle type of $g$

Fix a tuple $h=(h_1,\ldots,h_k)$. Its cycle under $g$ follows the successive translates of $h$ by powers of $g$. If $g^r\cdot h=h$ for $r>0$, comparing first coordinates gives $g^r h_1=h_1$, hence $g^r=1$ by right cancellation. Conversely, $g^r=1$ fixes every coordinate. Thus the first positive return time equals the @[order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order of $g$, independently of the tuple.

If $|G|=n$ is finite and $d=\operatorname{ord}(g)$, all $n^k$ tuples belong to @[disjoint cycles]cu:algebra:final-exam-prep:group-theory:s1-3:th:cycle-decomposition of length $d$. The @[cycle type]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation is therefore

$$
\boxed{d^{\,n^k/d}.}
$$

If there are $c$ cycles, their disjoint union contains $cd=n^k$ tuples, so $c=n^k/d$. The exponent counts how many $d$-cycles occur, including @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set when $d=1$.

For infinite $G$, the same return-time argument gives only $d$-cycles if $g$ has finite order $d$, and only infinite cycles, indexed by $\Z$, if $g$ has infinite order. To count them, fix a representative $(1,a_2,\ldots,a_k)$ from (a). Its $G$-orbit consists exactly of $(t,ta_2,\ldots,ta_k)$ for $t\in G$. Within this orbit the first coordinate determines the rest, and successive powers of $g$ send $t$ through the @[right coset]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets $\langle g\rangle t$. Thus there is one cycle per right coset, or $[G:\langle g\rangle]$ cycles by the @[definition of index]cu:algebra:final-exam-prep:group-theory:s3-2:df:index. Multiplying by the number of $G$-orbits gives $[G:\langle g\rangle]\,|G|^{k-1}$ cycles in all.
