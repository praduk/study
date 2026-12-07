For $\sigma\in S_n$, an **inversion** is a pair $i<j$ with $\sigma(i)>\sigma(j)$. Let $I(\sigma)$ be the number of inversions. Its **sign** is $\sgn(\sigma)=(-1)^{I(\sigma)}$. A @[permutation]cu:algebra:final-exam-prep:group-theory:s1-3:df:permutations is **even** when its sign is $1$ and **odd** when its sign is $-1$.

Every permutation $\sigma \in S_n$ can be expressed as a product of @[transpositions]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation. Write $\sigma=\tau_1\tau_2\cdots\tau_k$.

Swapping two adjacent positions in a list changes the inversion count by one. Swapping positions $i<j$ takes $2(j-i)-1$ adjacent swaps (move one letter across and the other back). Each transposition therefore changes inversion parity. Starting from the identity gives $\sgn(\sigma)=(-1)^k$ for every factorization. Joining factorizations now gives $\sgn(\sigma\tau)=\sgn(\sigma)\sgn(\tau)$.

* **Even Permutation:** A permutation $\sigma$ is **even** if it can be written as a product of an even number of transpositions ($k$ is even). Its sign is $\operatorname{sgn}(\sigma) = +1$.
* **Odd Permutation:** A permutation $\sigma$ is **odd** if it can be written as a product of an odd number of transpositions ($k$ is odd). Its sign is $\operatorname{sgn}(\sigma) = -1$.

For a single cycle of length $m\ge2$, a product of $m-1$ transpositions is

$$
(a_1\;a_2\;\dots\;a_m)=(a_1\;a_m)(a_1\;a_{m-1})\cdots(a_1\;a_2).
$$

Therefore, a cycle of **odd length** is an **even permutation**, and a cycle of **even length** is an **odd permutation**.
