### (a) Two subgroup products that both fail

Take $G=S_3$, $H=\{1,(12)\}$ and $K=\{1,(23)\}$. These are subgroups since each @[transposition]cu:algebra:final-exam-prep:group-theory:s1-3:df:cycle-notation squares to the identity. Their only common element is the identity. By the @[product-size formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size,

$$
|HK|=|KH|=\frac{|H||K|}{|H\cap K|}=4.
$$

Explicitly, composing right to left, $HK$ consists of $1,(12),(23),(123)$, while $KH$ consists of $1,(12),(23),(132)$. The last permutation in each list is the product of the two nonidentity choices in that order. Since $|S_3|=6$ and four does not divide six, @[Lagrange’s theorem]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange rules out either product being a subgroup. This disproves the claim.

### (b) Realize left multiplication by matrices

Let $n=|G|$, and label the @[standard basis]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis of $\C^n$ by $e_h$ for $h\in G$. For $g\in G$ define a @[linear map]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-map by $T_g(e_h)=e_{gh}$. Specifying the images of a basis determines the map on all vectors by linearity. Left multiplication by $g$ permutes the indices with inverse left multiplication by $g^{-1}$. Hence $T_g$ is invertible and gives a matrix in the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups.

On every basis vector we have

$$
T_gT_k(e_h)=T_g(e_{kh})=e_{gkh}=T_{gk}(e_h).
$$

Thus $g\mapsto T_g$ preserves multiplication. To check injectivity, suppose $T_g=T_k$. Evaluation at $e_1$ gives $e_g=e_k$, so $g=k$. We have constructed the required @[embedding]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms in $\GL_{|G|}(\C)$, the matrix version of @[Cayley’s embedding]cu:algebra:final-exam-prep:group-theory:s4-2:th:cayley.
