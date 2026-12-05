**Start with three noncollinear points.** Pick $a,b$ and then $c$ off their three-point line. Write $d,e,f$ for the third points on $ab,ac,bc$ respectively. These are distinct from one another and from $a,b,c$, since otherwise a pair would lie on two different lines. Let $h$ be the seventh point.

**Force the remaining lines.** Through $a$, the two known lines account for $b,d,c,e$. The other two companions are therefore $f,h$, giving $\{a,f,h\}$. Similarly $\{b,e,h\}$ and $\{c,d,h\}$ are lines. Through $d$, lines already account for $a,b,c,h$, leaving $\{d,e,f\}$ as the last line. All seven lines are now determined.

**Assign coordinates.** Label $a,b,c$ by the standard basis of $\F_2^3$. Label $d=a+b$, $e=a+c$, $f=b+c$, $h=a+b+c$. On every listed line the three vectors sum to zero, and each line is precisely the set of nonzero members of the plane spanned by two of them. This relabeling is the claimed incidence isomorphism.
