If $G$ was abelian it'd have $n$ conjugacy classes, but we have that $G$ is not abelian.

We have that
$$
|G| = |Z(G)| + \sum_{x} [G:C_G(x)]
$$
where the sum is performed over representatives $x$ of conjugacy classes that are not central.

Let $x$ be one of the representatives of one of the conjugacy classes that are not central (for central conjugacy classes, they're already central so the number of elements in them is at most $n/2$).  $Z(G)$ is a subgroup of $C_G(x)$ because if $g\in Z(G)$ then $g\in C_G(g)$ so $Z(G)\subseteq C_G(x)$.  However, $x$ commutes with itself and is not in $Z(G)$.  So $[C_G(x):Z(G)] \ge 2$.

We have
$$
n [G:Z(G)] = [G:C_G(x)][C_G(x):Z(G)] \ge 2[G:C_G(x)],
$$
and upon further simplification
$$
\frac{n}{2} \ge [G:C_G(x)].
$$

So the number of elements in each conjugacy class $[G:C_G(x)]$ is at most $n/2$.
