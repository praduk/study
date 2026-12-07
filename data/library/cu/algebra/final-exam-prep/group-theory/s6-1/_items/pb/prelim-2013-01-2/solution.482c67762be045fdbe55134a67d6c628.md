### (a) Intersecting with a normal subgroup preserves Sylow order

Write $L=HK$, which is a @[subgroup]cu:algebra:final-exam-prep:group-theory:s3-2:th:subgroup-products since $H$ and $K$ are normal in $G$. Fix $P\in\Syl_p(L)$. First let $N$ be any @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality of $L$. The product $PN$ is a subgroup of $L$, and the @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size gives

$$
\begin{aligned}
[PN:P]&=\frac{|PN|}{|P|}
=\frac{|P||N|}{|P\cap N|\,|P|}\\
&=\frac{|N|}{|P\cap N|}=[N:P\cap N].
\end{aligned}
$$

The right side divides $[L:P]$, since $[L:P]=[L:PN][PN:P]$ by @[multiplication of subgroup indices]cu:algebra:final-exam-prep:group-theory:s3-2:th:index-tower. The index $[L:P]$ is coprime to $p$ because $P$ contains the full $p$-part of $|L|$. Thus $[N:P\cap N]$ is coprime to $p$ too. Since $P\cap N$ is a subgroup of the $p$-group $P$, its order is a power of $p$. The factorization $|N|=|P\cap N|\,[N:P\cap N]$ now shows it is a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language of $N$.

Apply this observation to $H,K,H\cap K$, all normal in $L$ because conjugation in $L$ preserves both factors and their intersection. It gives the first two claims and also identifies $P\cap H\cap K$ as Sylow in $H\cap K$.

### (a) Why the two intersections fill $P$

Write $m_p$ for the largest power of $p$ dividing a positive integer $m$. The product set $(P\cap H)(P\cap K)$ lies in $P$, since both factors lie in $P$. Its size by the product formula is

$$
\frac{|P\cap H|\,|P\cap K|}{|P\cap H\cap K|}
=\frac{|H|_p\,|K|_p}{|H\cap K|_p}
=|HK|_p=|P|.
$$

For the penultimate equality, take the exponent of $p$ on both sides of $|HK|\,|H\cap K|=|H|\,|K|$. A subset of the finite set $P$ with the same size must be all of $P$, proving the claimed factorization.

### (b) Why every Sylow subgroup of $HK$ is normal

If $H,K$ are finite @[nilpotent groups]cu:algebra:final-exam-prep:group-theory:s6-1:df:nilpotent-class, every Sylow subgroup in each is normal by the @[finite nilpotence criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite, hence @[unique for its prime]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal. Thus $P\cap H$ is the unique Sylow $p$-subgroup of $H$. Conjugation by an element of $L$ preserves $H$ and subgroup orders, so it sends $P\cap H$ to itself. This is the @[characteristic-in-normal principle]cu:algebra:final-exam-prep:group-theory:s4-4:th:characteristic-in-normal. The identical reasoning fixes $P\cap K$. Hence it fixes their product $P$ as a set. This works for every prime dividing $|L|$ and every corresponding Sylow subgroup. Applying the finite nilpotence criterion to $L$ proves that $HK$ is nilpotent.
