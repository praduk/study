### The largest prime leaves only $pq$ places

Reorder the three distinct primes so $p<q<r$. Assume for contradiction that $G$ is @[simple]cu:algebra:final-exam-prep:group-theory:s3-4:df:simple-series. For each prime the @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language has that prime's order, so it is nontrivial and proper. Its @[Sylow count cannot be one]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal.

Consider $n_r$ first. By @[Sylow counting]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow it divides $pq$, so its possible values are $1,p,q,pq$. Both $p$ and $q$ lie strictly between $1$ and $r$ and therefore cannot be congruent to one modulo $r$. The value $1$ is already excluded. Thus simplicity would force $n_r=pq$. If $pq$ fails the congruence too, we already have a contradiction. In the remaining case we can count those $pq$ subgroups.

Each of those subgroups contributes $r-1$ distinct @[elements of order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order $r$. No two contributions overlap because each nonidentity member @[generates its prime-order subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:prime-order-group. The number of elements that do **not** have order $r$, including the identity, is consequently

$$
pqr-pq(r-1)=pq.
$$

### The middle prime needs more than $pq$ places

Now $n_q$ divides $pr$, so its candidates are $1,p,r,pr$. Simplicity excludes $1$, and $1<p<q$ excludes $p$ by the congruence $n_q\equiv1\pmod q$. Hence there are at least $r$ subgroups of order $q$.

By the same generator count, they contribute at least $r(q-1)$ distinct elements of order $q$, all of which must fit in the $pq$ places above. But $q-1\ge p$ because $q>p$, and $r>q$, giving $r(q-1)\ge rp>qp$. This contradiction rules out simplicity.
