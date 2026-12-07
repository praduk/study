Suppose $G$ acts transitively on sets $X$ and $Y$ where $1<|X|<|Y|=p$ and $p$ is prime. Show that $G$ is not simple.

Let $G$ act on $X$ and induce homomorphisms
$$
\phi:G\to S_X 
$$

Because the action is transitive, they are not trivial and there is only one orbit. If $G$ is simple, it forces $\phi$ to be injective becauer the kernel has to be trivial or all of $G$, so by first isomorphism theorem $|G| \mid |X|!$.

By Orbit-Stabilizer for some $y\in Y$.
$$
|G| = |Y||\Stab_G(y)| \implies p = |Y| = [G:\Stab_G(y)] \text { and } p \mid |G|
$$

We $p \mid |G|$ but $|G| \mid |X|!$ so $p \mid |X|!$.  Contradiction because $p$ cannot divide $|X|!$.
