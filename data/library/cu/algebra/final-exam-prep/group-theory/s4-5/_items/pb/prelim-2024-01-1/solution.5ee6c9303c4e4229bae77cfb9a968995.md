### (a) A five-element group of matrices

An invertible matrix has two @[linearly independent]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-independence columns. Over $\F_5$ there are $25-1$ choices for the first column and $25-5$ choices outside its span for the second. Thus the @[general linear group order formula]cu:algebra:final-exam-prep:group-theory:s1-4:th:linear-group-laws gives $|G|=24\cdot20=480$. Its largest power of five is $5$, so this is the order we need.

For $t\in\F_5$ put

$$
u_t=\begin{pmatrix}1&t\\0&1\end{pmatrix}.
$$

Each @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace is one. Multiplying gives $u_tu_s=u_{t+s}$, with identity $u_0$ and inverse $u_{-t}$. The upper-right entry recovers $t$, so $t\mapsto u_t$ is an @[isomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:isomorphism from $(\F_5,+)$ to $U=\{u_t:t\in\F_5\}$. In particular $U=\langle u_1\rangle\cong C_5$ is a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language.

### (b) Identify and count its normalizer

The vector $(x,y)$ is sent to $(x+ty,y)$. It is fixed by all $u_t$ precisely when $y=0$, as taking $t=1$ shows. Thus the common fixed vectors form the line $L=\F_5(1,0)$. If $g$ @[normalizes]cu:algebra:final-exam-prep:group-theory:s2-2:df:normalizer $U$ and $v\in L$, then for every $u\in U$,

$$
u(gv)=g(g^{-1}ug)v=gv,
$$

since $g^{-1}ug\in U$. Thus $g$ preserves $L$ and its first column must be $(a,0)$ with $a\ne0$.

Conversely every invertible matrix of this form normalizes $U$. Indeed, writing $g=\left(\begin{smallmatrix}a&b\\0&d\end{smallmatrix}\right)$ with $a,d\ne0$, the two products have the forms

$$
g u_t=\begin{pmatrix}a&at+b\\0&d\end{pmatrix},
\qquad
u_x g=\begin{pmatrix}a&b+xd\\0&d\end{pmatrix}.
$$

To make the upper-right entries equal, solve $at+b=b+xd$ for $x$. Since $d\ne0$, the unique solution is $x=at/d$. Thus $gu_tg^{-1}=u_{at/d}$. As $t$ varies, $at/d$ runs through all of $\F_5$. Thus the normalizer consists of exactly these matrices. The entries $a,b,d$ have $4,5,4$ choices, so its order is $80$. The @[normalizer-index formula]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow now gives $n_5=[G:N_G(U)]=480/80=6$.
