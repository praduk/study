Restrict the quotient projection to $H$, and write $J=\{hN:h\in H\}\le G/N$ for its image. Each fiber on $H$ is a coset of $H\cap N$ in $H$. Counting the fibers gives $|H|=|J|\,|H\cap N|$. Also $|J|$ divides $|G/N|=[G:N]$ @[by Lagrange]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange. Coprimality forces $|J|=1$, so $hN=N$ for every $h\in H$. Thus $H\le N$.

```tikzcd
\begin{tikzcd}
	& G & \\
	& HN \\
	N && H \\
	& {H\cap N}
	\arrow[no head, from=1-2, to=2-2]
	\arrow["\shortmid"{marking}, no head, from=2-2, to=3-1]
	\arrow[no head, from=2-2, to=3-3]
	\arrow[no head, from=3-1, to=4-2]
	\arrow["\shortmid"{marking}, no head, from=3-3, to=4-2]
\end{tikzcd}
```

**Uses** · @[normality and quotient multiplication]cu:algebra:final-exam-prep:group-theory:s3-1:th:normal-criteria · @[fibers are kernel cosets]cu:algebra:final-exam-prep:group-theory:s3-1:th:fiber-theorem · @[integer divisibility and gcd]math:num:divisibility:df:divisibility-gcd
