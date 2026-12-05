**Strategy.** Count bases for the group order and use the determinant for the index. To count elements of order three, describe a matrix near the identity by its image line and kernel.

1. **Count invertible matrices.** **(a)** In the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups, the columns must form an ordered basis by @[the ordered-basis count]cu:algebra:final-exam-prep:group-theory:s1-4:th:ordered-bases. The first column can be any of $9-1=8$ nonzero vectors; the second can be any of the $9-3=6$ vectors outside the first one's span. Thus $|G|=48$.

2. **Find the determinant kernel.** **(b)** The @[determinant product law]cu:algebra:final-exam-prep:group-theory:s1-4:th:determinant-product makes $\det:G\to\F_3^\times$ a homomorphism. Both signs occur via $\operatorname{diag}(\pm1,1)$. Its kernel is $H$, giving index two by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso.

3. **Study the nilpotent part.** **(c)** If $A$ has order three, write $N=A-I$. In characteristic three, $N^3=A^3-I=0$, and $N\ne0$. In dimension two this forces $N^2=0$: otherwise $v,Nv,N^2v$ with $N^2v\ne0$ would be independent, as one sees by applying $N^2$ and then $N$ to any relation. Thus the image of $N$ lies in its kernel. Both are the same line $L$ because $N\ne0$ and the space has dimension two.

4. **Reverse the construction.** Conversely, fix a line $L$, choose a nonzero vector $\ell\in L$ once, and @[extend it to a basis]cu:algebra:final-exam-prep:group-theory:s1-4:th:basis-extension $\ell,w$. A map $N$ with this image and kernel is determined by $N\ell=0$ and $Nw\in\{\ell,-\ell\}$; either choice works. Then $I+N$ has cube $I$ and is not the identity, so has order three.

5. **Count the matrices.** @[The eight nonzero vectors fall into four lines]cu:algebra:final-exam-prep:group-theory:s1-4:th:line-count with two nonzero vectors each. This gives $4\cdot2=8$ elements.
