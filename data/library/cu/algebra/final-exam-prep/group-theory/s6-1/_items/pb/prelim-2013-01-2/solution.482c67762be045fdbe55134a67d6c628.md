**Strategy.** Intersect a Sylow subgroup with each normal factor and compare the prime parts of their orders. Then test whether the resulting Sylow subgroup is normal in the product.

1. **Intersect with a normal subgroup.** **(a)** Write $L=HK$, a group by @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size. If $N\trianglelefteq L$, choose a Sylow subgroup $S$ of $N$ and a Sylow subgroup of $L$ containing it. By @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy and @[containment]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-containment the latter is a conjugate of $P$. Conjugating back keeps $S$ inside $N$, so $P\cap N$ contains a Sylow subgroup of $N$ and is itself a $p$-subgroup. It is therefore Sylow in $N$.

2. **Compare the prime parts of the orders.** Apply this to $H,K$ and $H\cap K$, each normal in $L$. Write $m_p$ for the largest power of $p$ dividing an integer $m$. Then the product of $P\cap H$ and $P\cap K$ lies in $P$ and its size by @[the subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size is

   $$
   \frac{|H|_p|K|_p}{|H\cap K|_p}=|HK|_p=|P|.
   $$

   It must be all of $P$.

3. **Prove invariance of the two factors.** **(b)** In a finite nilpotent group every Sylow subgroup is unique by @cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite. Thus the two factors $P\cap H$ and $P\cap K$ are characteristic in $H,K$, respectively: every automorphism preserves subgroup orders. Since $H,K$ are normal in $L$, conjugation in $L$ leaves each factor invariant (@[A characteristic subgroup of a normal subgroup is normal]cu:algebra:final-exam-prep:group-theory:s4-4:th:characteristic-in-normal).

4. **Conclude nilpotence.** It leaves their product $P$ invariant too. Every Sylow subgroup of $L$ is consequently normal, and @cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite proves $L$ nilpotent.
