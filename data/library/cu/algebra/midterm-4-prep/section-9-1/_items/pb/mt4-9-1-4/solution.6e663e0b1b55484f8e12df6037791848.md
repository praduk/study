Let $R=\mathbb{Q}[x,y]$.

Recall that an ideal $I$ of $R$ is prime if and only if $R/I$ is an integral domain, and maximal if and only if $R/I$ is a field.

**1. Prove $(x)$ is prime but not maximal.**

Define the evaluation homomorphism
$$
\begin{aligned}
\varphi:\mathbb{Q}[x,y]&\to\mathbb{Q}[y]\\
f(x,y)&\mapsto f(0,y).
\end{aligned}
$$

This map is surjective, and $\ker\varphi=(x)$.

By the First Isomorphism Theorem,
$$
\mathbb{Q}[x,y]/(x)\cong\mathbb{Q}[y].
$$

Since $\mathbb{Q}[y]$ is an integral domain, $(x)$ is prime.

However, $\mathbb{Q}[y]$ is not a field because $y$ has no multiplicative inverse in $\mathbb{Q}[y]$. Therefore, $(x)$ is not maximal.

**2. Prove $(x,y)$ is maximal (and hence prime).**

Define the evaluation homomorphism
$$
\begin{aligned}
\psi:\mathbb{Q}[x,y]&\to\mathbb{Q}\\
f(x,y)&\mapsto f(0,0).
\end{aligned}
$$

This map is surjective, and $\ker\psi=(x,y)$.

By the First Isomorphism Theorem,
$$
\mathbb{Q}[x,y]/(x,y)\cong\mathbb{Q}.
$$

Since $\mathbb{Q}$ is a field, $(x,y)$ is maximal. Since every maximal ideal in a commutative ring with identity is prime, $(x,y)$ is also prime.

Thus, both $(x)$ and $(x,y)$ are prime ideals, but only $(x,y)$ is maximal.
