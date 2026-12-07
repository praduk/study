### Decompose the space into three eigenspaces

Let $\omega=e^{2\pi i/3}$. If $Av=\lambda v$ for $v\ne0$, then $A^3v=\lambda^3v=v$, so the only possible @[eigenvalues]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenvalue are $1,\omega,\omega^2$. We must also show there are enough eigenvectors to form a basis.

For each $\lambda\in\Lambda=\{1,\omega,\omega^2\}$ and any vector $v$, form

$$
v_\lambda=\frac{v+\lambda^{-1}Av+\lambda^{-2}A^2v}{3}.
$$

Multiplying by $A$ shifts the terms forward. Since $A^3v=v$ and $\lambda^{-2}=\lambda$, we obtain

$$
Av_\lambda
=\frac{Av+\lambda^{-1}A^2v+\lambda v}{3}
=\lambda\frac{v+\lambda^{-1}Av+\lambda^{-2}A^2v}{3}
=\lambda v_\lambda.
$$

Thus $v_\lambda$ lies in the @[eigenspace]cu:algebra:final-exam-prep:group-theory:s1-4:df:eigenspace $E_\lambda$, possibly as its zero vector.

Adding over $\lambda$ recovers $v$. Indeed, the three coefficients of $v$ sum to $1$, and each of the other two coefficient sums is $(1+\omega+\omega^2)/3=0$. To see that the sum is direct, apply the same formula for $v_\lambda$ to a vector $w\in E_\mu$. It gives

$$
\frac{1+(\mu/\lambda)+(\mu/\lambda)^2}{3}w.
$$

This equals $w$ if $\mu=\lambda$ and zero otherwise, since either nonidentity cube root satisfies $1+t+t^2=0$. The formula therefore recovers the $\lambda$-component of any proposed decomposition, proving uniqueness.

### Classify the matrices by multiplicities

Choose a basis of each eigenspace. The @[direct-sum basis theorem]cu:algebra:final-exam-prep:group-theory:s1-4:th:direct-sum-basis gives a basis of $\C^3$ by joining them. In that basis the matrix is diagonal with $a$ entries $1$, $b$ entries $\omega$, and $c$ entries $\omega^2$, where $a,b,c\ge0$ and $a+b+c=3$. Every such @[diagonal matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes cubes to $I$, so all these triples occur.

Matrices with the same triple have the same diagonal representative by ordering their bases this way. Conversely, if $B=SAS^{-1}$, then $S$ maps $E_\lambda(A)$ bijectively onto $E_\lambda(B)$ since $B(Sv)=S(Av)$. Thus different triples give different similarity classes. For $a=0,1,2,3$ there are respectively $4,3,2,1$ choices for $b$ (and $c$ is determined), giving $\boxed{10}$ classes.
