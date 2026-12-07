### (b) A field automorphism can move the subgroup

Applying a @[field automorphism]cu:algebra:final-exam-prep:group-theory:s4-3:df:field-extension-notation $\sigma$ entrywise preserves matrix products because each entry of $AB$ is a sum of products, and $\sigma$ preserves both operations. It also preserves invertibility, since applying it to $AA^{-1}=I$ gives an inverse for $\sigma(A)$. But a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms from $G$ to itself must send every member back into the specified $G$.

Take $n=1$, $K=\C$, $F=\R$ and $\sigma(z)=\overline z$. In $\GL_1(\C)=\C^\times$, choose the @[cyclic subgroup]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic $G=\langle1+i\rangle$. Its members are exactly $(1+i)^k$ for $k\in\Z$. The conjugate of the generator is $1-i$. Were this in $G$, taking absolute values would give

$$
\sqrt2=|1-i|=|1+i|^k=(\sqrt2)^k.
$$

Since $\sqrt2>1$, this forces $k=1$, yet $1-i\ne1+i$. Thus even the generator leaves $G$, and **(b) is false**.

### (c) Taking entrywise norms can destroy invertibility

Again use $\C/\R$. For any real number $r$, its norm is $r\overline r=r^2$. Take $G=\GL_2(\R)$ and

$$
A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

Its @[determinant]cu:algebra:final-exam-prep:group-theory:s1-4:df:det-trace is $-2\ne0$, so it belongs to the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups. Squaring its entries gives the all-ones matrix. That matrix has identical columns and determinant zero, hence lies outside $\GL_2(\R)$. The proposed operation fails to land in its target, so **(c) is false**.
