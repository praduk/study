# Show $G$ is cyclic
Choose $g\in G$ with $g\ne 1$. Since $\langle g\rangle$ is a nontrivial subgroup, the hypothesis implies
$$
G=\langle g\rangle.
$$
Thus $G$ is cyclic.

# Show $G$ is not infinite
If $g$ had infinite order, then $\langle g^2\rangle$ would be a nontrivial proper subgroup of $G$.

# Show $G$ does not have composite order
Write $|G|=n>1$. If $n$ were composite, we could write $n=ab$ with $1<a,b<n$. Then $g^a$ would have order
$$
|g^a|=\frac{n}{a}=b,
$$
so $\langle g^a\rangle$ would be a nontrivial proper subgroup of $G$, again a contradiction.

Hence $|G|$ is prime. $\blacksquare$
