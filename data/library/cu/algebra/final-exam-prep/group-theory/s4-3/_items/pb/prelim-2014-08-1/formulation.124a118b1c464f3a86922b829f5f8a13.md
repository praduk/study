Let $H$ be a @[normal subgroup]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality of prime index $p$ in a group $G$. Let $a\in H$. Its @[conjugacy class]cu:algebra:final-exam-prep:group-theory:s4-3:df:conjugacy inside $G$ has size $m$. Show that its conjugacy class inside $H$ has size either $m$ or $m/p$.



```tikzcd
\begin{tikzcd}
	& G & \\
	& HC \\
	{a\in H} & {} & {C_G(a)=C} \\
	& {H\cap C_G(a) = C_H(a)}
	\arrow["{1 \text{ or } p}", no head, from=1-2, to=2-2]
	\arrow["{1 \text{ or } p}"{inner sep=.8ex}, "\shortmid"{marking}, no head, from=2-2, to=3-1]
	\arrow["m", no head, from=2-2, to=3-3]
	\arrow[no head, from=3-1, to=4-2]
	\arrow["{1 \text{ or } p}"{inner sep=.8ex}, "\shortmid"{marking}, no head, from=3-3, to=4-2]
\end{tikzcd}
```
