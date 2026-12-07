### (a) Number of orbits

Every tuple $(h_1,\ldots,h_k)$ lies in the same @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit as
$$
h_1^{-1}\cdot(h_1,\ldots,h_k)
=
(1,h_1^{-1}h_2,\ldots,h_1^{-1}h_k).
$$
Thus every orbit contains a tuple whose first coordinate is $1$.

This representative is unique: if
$$
g\cdot(1,a_2,\ldots,a_k)=(1,b_2,\ldots,b_k),
$$
then comparison of the first coordinates gives $g=1$, so the tuples are equal.

Therefore the orbits correspond bijectively to the choices of the remaining $k-1$ coordinates. There are exactly
$$
\boxed{|G|^{k-1}\text{ orbits}.}
$$

### (b) Cycle type of $g$

For any positive integer $r$,
$$
\begin{aligned}
g^r\cdot(h_1,\ldots,h_k)=(h_1,\ldots,h_k)
&\iff g^r h_1=h_1\\
&\iff g^r=1.
\end{aligned}
$$
Hence, if $g$ has finite order $d$, every cycle has length exactly $d$.

In particular, if $|G|=n$ is finite, the $n^k$ tuples split into $n^k/d$ @[disjoint cycles]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation of length $d$. Thus
$$
\boxed{\text{Cycle type of }g=d^{\,n^k/d},\qquad d=\operatorname{ord}(g).}
$$
Here the exponent denotes the number of $d$-cycles.

If $G$ is infinite, the same cycle-length argument applies: elements of finite order $d$ have only $d$-cycles, and elements of infinite order have only infinite cycles. In general, the number of cycles is
$$
[G:\langle g\rangle]\,|G|^{k-1}.
$$
Indeed, the ratios $h_1^{-1}h_2,\ldots,h_1^{-1}h_k$ remain fixed, while the first coordinate runs through a @[right coset]cu:algebra:final-exam-prep:group-theory:s3-1:df:fibers-cosets $\langle g\rangle h_1$.
