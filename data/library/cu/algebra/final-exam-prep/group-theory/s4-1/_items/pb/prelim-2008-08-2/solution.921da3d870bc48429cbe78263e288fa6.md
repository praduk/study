### (a) Count pairs that fix $s$

Let $G\times G$ act by $(g,h)\cdot s=gsh^{-1}$, using the commuting left and @[right actions]cu:algebra:final-exam-prep:group-theory:s4-1:df:double-actions as in the question. A pair fixes $s$ precisely when $gsh^{-1}=s$, or equivalently $gs=sh$. Thus the common value $z$ must lie in $Gs\cap sG$.

For any such $z$, choose $g_0,h_0$ with $g_0s=z=sh_0$. Then $gs=z$ precisely when $g_0^{-1}g$ fixes $s$ on the left. The number of such $g$ is therefore the size of the left @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer, $|G|/|Gs|$ by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits. Similarly, $sh=z$ precisely when $hh_0^{-1}$ fixes $s$ on the right, giving $|G|/|sG|$ choices of $h$. For this fixed $z$, any choice of $g$ can be paired with any choice of $h$. Summing over $z$ gives

$$
|\Stab_{G\times G}(s)|=|Gs\cap sG|\frac{|G|}{|Gs|}\frac{|G|}{|sG|}.
$$

The @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit under $G\times G$ is $GsG$ since $h^{-1}$ ranges over all of $G$. Dividing $|G|^2$ by this stabilizer size gives

$$
\boxed{|GsG|=\frac{|Gs||sG|}{|Gs\cap sG|}.}
$$

### (b) Average the fixed-point counts

For finite $S$, @[Burnside’s lemma]cu:algebra:final-exam-prep:group-theory:s4-1:th:burnside counts orbits by averaging the number of points fixed by a group element. Here the acting group has $|G|^2$ elements, and the @[fixed points]cu:algebra:final-exam-prep:group-theory:s4-1:df:fixed-set of $(g,h)$ are exactly the $s$ with $gsh^{-1}=s$. Substitution gives the required count

$$
\frac{1}{|G|^2}\sum_{g,h\in G}|\{s\in S:gsh^{-1}=s\}|.
$$
