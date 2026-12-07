For $n\ge1$, the $n$th roots of unity are $\mu_n=\{z\in\C:z^n=1\}$ under multiplication. In polar coordinates a nonzero @[complex number]cu:algebra:final-exam-prep:df:number-systems is $re^{i\theta}=r(\cos\theta+i\sin\theta)$, where $r>0$ is its distance from zero and $\theta$ is its angle modulo $2\pi$. Raising this expression to the $n$th power and setting it equal to $1$ gives $r=1$ and $n\theta\in2\pi\Z$. Thus

$$
\mu_n=\{e^{2\pi i j/n}:0\le j<n\}.
$$

The $n$ distinct numbers are the powers of $e^{2\pi i/n}$. An arbitrary root of unity belongs to at least one such @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group; its @[element order]cu:algebra:final-exam-prep:group-theory:s1-1:df:element-order is the least $n$ for which it belongs to $\mu_n$.

A **primitive $n$th root of unity** is a root of unity whose element order is exactly $n$, equivalently one whose powers exhaust $\mu_n$.

For $n\ge3$, a **regular $n$-gon** is the plane figure obtained by joining $n$ equally spaced points on a circle in their order around it, including the last to the first. The points are its **vertices** and the joining segments are its **sides**. The roots in $\mu_n$ are the vertices of one such polygon on the unit circle $|z|=1$.
