**(a) Find a subgroup of full $5$-power order.** By the @[order of the general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:th:linear-group-laws, $|G|=(25-1)(25-5)=480$. Its $5$-part is five. For $t\in\mathbb F_5$ set

$$
u_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}.
$$

The identity $u_tu_s=u_{t+s}$ makes $t\mapsto u_t$ an isomorphism from $(\mathbb F_5,+)$ onto $U=\{u_t:t\in\mathbb F_5\}$. Thus $U\cong C_5$ and is a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language.

**(b) Identify the normalizer by a fixed line.** A vector $(x,y)$ is fixed by every $u_t$ exactly when $y=0$. Write $L=\mathbb F_5(1,0)$ for this line. If $g$ belongs to the @[normalizer]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer of $U$ and $v\in L$, then $u(gv)=g(g^{-1}ug)v=gv$ for every $u\in U$. Thus $g$ preserves $L$.

**Verify the converse and count.** Every invertible matrix preserving $L$ has the form $g=\left(\begin{smallmatrix}a&b\\0&d\end{smallmatrix}\right)$ with $a,d\ne0$. Direct multiplication gives $gu_tg^{-1}=u_{at/d}$, so each such $g$ normalizes $U$. There are $4\cdot5\cdot4=80$ choices. The normalizer index in the @[Sylow counts]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow gives $n_5=480/80=6$.
