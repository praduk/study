### (a) Count pairs that fix $s$

Let $G\times G$ act by $(g,h)\cdot s=gsh^{-1}$, using the commuting left and @[right actions]cu:algebra:final-exam-prep:group-theory:s4-1:df:double-actions as in the question. Put $L=G\times\{1\}$ and $R=\{1\}\times G$. A pair fixes $s$ precisely when $gsh^{-1}=s$, or equivalently $gs=sh$. Thus the common value $z=gs=sh$ must lie in $\Orb_L(s)\cap\Orb_R(s)$.

For any such $z$, choose $g_0,h_0$ with $g_0s=z=sh_0$. Then $gs=z$ precisely when $g_0^{-1}g$ fixes $s$ on the left. The number of such $g$ is therefore the size of the left @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, $|\Stab_L(s)|=|G|/|\Orb_L(s)|$ by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits. Similarly, $sh=z$ precisely when $hh_0^{-1}$ fixes $s$ on the right, giving $|\Stab_R(s)|=|G|/|\Orb_R(s)|$ choices of $h$. For this fixed $z$, any choice of $g$ can be paired with any choice of $h$. Summing over $z$ gives

$$
\begin{aligned}
|\Stab_{G\times G}(s)|
 &=|\Orb_L(s)\cap\Orb_R(s)|\\
 &\quad{}\cdot\frac{|G|}{|\Orb_L(s)|}\frac{|G|}{|\Orb_R(s)|}.
\end{aligned}
$$

The @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit $\Orb_{G\times G}(s)$ consists of all $gsh$ with $g,h\in G$ since $h^{-1}$ ranges over all of $G$. Dividing $|G|^2$ by this stabilizer size gives

$$
\boxed{|\Orb_{G\times G}(s)|=\frac{|\Orb_L(s)|\,|\Orb_R(s)|}{|\Orb_L(s)\cap\Orb_R(s)|}.}
$$

### (b) Average the fixed-point counts

For finite $S$, @[Burnside’s lemma]cu:algebra:final-exam-prep:group-theory:s4-1:th:burnside counts orbits by averaging the number of points fixed by a group element. Here the acting group has $|G|^2$ elements, and the @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set of $(g,h)$ are exactly the $s$ with $gsh^{-1}=s$. Substitution gives the required count

$$
\frac{1}{|G|^2}\sum_{g,h\in G}|\{s\in S:gsh^{-1}=s\}|.
$$
