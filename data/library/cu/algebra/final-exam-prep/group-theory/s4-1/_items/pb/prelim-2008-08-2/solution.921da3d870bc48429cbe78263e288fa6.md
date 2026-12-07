### (a) Which pairs fix the chosen point?

Fix $s\in S$. The commuting left and @[right actions]cu:algebra:final-exam-prep:group-theory:s4-1:df:double-actions give $(g,h)\cdot s=(gs)h^{-1}$. By the definition of the @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, we want to count the ordered pairs $(g,h)$ for which $(gs)h^{-1}=s$. Acting on both sides on the right by $h$ gives $gs=sh$. Conversely, acting on this equality on the right by $h^{-1}$ gives back $(gs)h^{-1}=s$.

For a pair satisfying $gs=sh$, call that point $z$. It is reached from $s$ in two ways: by $g$ acting on the left and by $h$ acting on the right. The two sets of reachable points are

$$
\Orb_L(s)=\{gs:g\in G\},\qquad
\Orb_R(s)=\{sh:h\in G\}.
$$

The second set is also $\{sh^{-1}:h\in G\}$ because inversion permutes $G$. Hence the possible values of $z$ form the intersection $I=\Orb_L(s)\cap\Orb_R(s)$. Every $z\in I$ really occurs: membership in the first orbit supplies a $g$ with $gs=z$, and membership in the second supplies an $h$ with $sh=z$. The point $s$ itself belongs to $I$ by taking $g=h=1$.

### Count pairs for one value of $z$, then add

Fix one $z\in I$ and choose $g_0,h_0$ with $g_0s=z=sh_0$. To count the choices of $g$ reaching $z$, act on the left by $g_0^{-1}$:

$$
gs=g_0s\iff(g_0^{-1}g)s=s.
$$

In other words, $u=g_0^{-1}g$ fixes $s$ on the left, and $g=g_0u$. Conversely, every $u$ fixing $s$ gives $(g_0u)s=g_0(us)=z$.
Multiplication by $g_0$ is a bijection from the left stabilizer (identified with $\{u\in G:us=s\}$) onto those choices. Likewise,

$$
sh=sh_0\iff s(hh_0^{-1})=s.
$$

Here $v=hh_0^{-1}$ fixes $s$ on the right, and $h=vh_0$. Conversely, each such $v$ gives $s(vh_0)=(sv)h_0=z$.
Thus there are $|\Stab_L(s)|$ choices for $g$ and $|\Stab_R(s)|$ choices for $h$. Each choice of $g$ can be paired with each choice of $h$ reaching this particular $z$. We **multiply** the two counts for that reason.

Now we **add** those products, one for each $z\in I$. This counts every fixing pair exactly once because the pair determines its unique point $z=gs=sh$. The counts just obtained are the same for every $z$, giving

$$
\begin{aligned}
|\Stab_{G\times G}(s)|
&=\sum_{z\in I}|\{g:gs=z\}|\,|\{h:sh=z\}|\\
&=\sum_{z\in I}|\Stab_L(s)|\,|\Stab_R(s)|\\
&=|I|\,|\Stab_L(s)|\,|\Stab_R(s)|.
\end{aligned}
$$

### Convert the pair count into the size of the orbit

By @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits, the size of an acting finite group equals the size of an @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit times the size of its stabilizer. Both $L=G\times\{1\}$ and $R=\{1\}\times G$ have $|G|$ elements. Applying the theorem separately to their two actions therefore gives

$$
|\Stab_L(s)|=\frac{|G|}{|\Orb_L(s)|},\qquad
|\Stab_R(s)|=\frac{|G|}{|\Orb_R(s)|}.
$$

Substitute both expressions into the pair count:

$$
\begin{aligned}
|\Stab_{G\times G}(s)|
&=|I|\frac{|G|}{|\Orb_L(s)|}\frac{|G|}{|\Orb_R(s)|}\\
&=\frac{|I|\,|G|^2}{|\Orb_L(s)|\,|\Orb_R(s)|}.
\end{aligned}
$$

Finally apply orbit–stabilizer to the **whole** group $G\times G$, which has $|G|^2$ ordered pairs. Dividing by the stabilizer size just found amounts to multiplying by its reciprocal:

$$
\begin{aligned}
|\Orb_{G\times G}(s)|
&=\frac{|G|^2}{|\Stab_{G\times G}(s)|}\\
&=|G|^2\frac{|\Orb_L(s)|\,|\Orb_R(s)|}{|I|\,|G|^2}\\
&=\boxed{\frac{|\Orb_L(s)|\,|\Orb_R(s)|}{|\Orb_L(s)\cap\Orb_R(s)|}}.
\end{aligned}
$$

The last line cancels $|G|^2$ and writes out the definition of $I$.

### A count you can check by hand

Take $G=S=\Z/12\Z$ with $s=0$. Let $g$ act on the left by adding $2g$, and let $h$ act on the right by adding $3h$. These translations commute. In additive notation the combined action sends $0$ to $2g-3h$, so a pair fixes $0$ exactly when $2g=3h$ modulo $12$.

The left orbit is $\{0,2,4,6,8,10\}$ and the right orbit is $\{0,3,6,9\}$. Their intersection consists of just $0$ and $6$. These give the two terms in the sum:

- For $z=0$, the allowed $g$ are $0,6$, and the allowed $h$ are $0,4,8$. This gives $2\cdot3=6$ pairs.
- For $z=6$, the allowed $g$ are $3,9$, and the allowed $h$ are $2,6,10$. This gives another $2\cdot3=6$ pairs.

There are $6+6=12$ fixing pairs out of $12^2=144$. Orbit–stabilizer gives a two-sided orbit of size $144/12=12$. Using only the two orbit sizes and their overlap in the orbit formula gives the same answer, $(6\cdot4)/2=12$.

### (b) Count the two-sided orbits

Assume $S$ is finite. For a fixed pair $(g,h)$, its @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set are all $s\in S$ satisfying $(g,h)\cdot s=s$, or $gsh^{-1}=s$. Sum the number of these points over the $|G|^2$ pairs. To see what this sum counts, group the same incidences by points: each $s$ contributes once for every pair in its stabilizer. For a single two-sided orbit $O$, orbit–stabilizer gives $|\Stab_{G\times G}(s)|=|G|^2/|O|$ for each $s\in O$. Its $|O|$ points therefore contribute $|O|\cdot |G|^2/|O|=|G|^2$ incidences altogether.

Each orbit contributes exactly this many, so dividing the sum by $|G|^2$ counts the orbits, as in @[Burnside’s lemma]cu:algebra:final-exam-prep:group-theory:s4-1:th:burnside. This gives

$$
\#\{\text{two-sided orbits in }S\}
=\frac{1}{|G|^2}\sum_{g,h\in G}|\{s\in S:gsh^{-1}=s\}|.
$$
