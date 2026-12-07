### (a) Represent multiplication as a linear map

View $E=\F_{q^m}$ as a @[vector space]cu:algebra:final-exam-prep:group-theory:s1-4:df:maps-and-coordinates over its @[subfield]cu:algebra:final-exam-prep:group-theory:s4-3:df:field-extension-notation $\F_q$. To see the subfield inside $E$, the nonzero solutions of $u^q=u$ satisfy $u^{q-1}=1$. The @[finite multiplicative group]cu:algebra:final-exam-prep:group-theory:s5-2:th:early-finite-unit-cycle $E^\times$ is @[cyclic]cu:algebra:final-exam-prep:group-theory:s2-3:df:cyclic of order $q^m-1$, divisible by $q-1$. Hence these solutions form its @[subgroup of order q − 1]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-subgroups. Including $0$ gives $q$ solutions. They form a field: in characteristic $p$, the intermediate binomial coefficients in $(x+y)^p$ vanish, giving $x^p+y^p$. As $q$ is a power of $p$, iteration shows the $q$th-power map preserves sums and differences. It also preserves products, inverses of nonzero elements, and $0,1$, so its fixed elements form a subfield. This is the usual copy of $\F_q$. If $E$ has dimension $d$ over it, then a basis gives $q^d$ possible coordinate tuples. Thus $q^d=|E|=q^m$ forces $d=m$.

For $a\in E^\times$, define $L_a(v)=av$. Distributivity gives additivity, and $a(cv)=c(av)$ for $c\in\F_q$, so $L_a$ is linear over $\F_q$. Its inverse is $L_{a^{-1}}$. Fix a basis of $E$ and let $M_a$ be the corresponding invertible $m\times m$ matrix. The rule $a\mapsto M_a$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms because $L_a(L_b(v))=abv=L_{ab}(v)$. It is injective because $L_a(1)=a$, so different $a$ give different maps.

For $n>m$ let the extra $n-m$ coordinates stay fixed, sending $a$ to the block @[diagonal matrix]cu:algebra:final-exam-prep:group-theory:s1-4:df:matrix-shapes $\operatorname{diag}(M_a,I_{n-m})$. Multiplication acts on each block separately, and the first block still determines $a$. This gives the required injection into the @[general linear group]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-groups for every $m\le n$.

### (b) A generator over $\F_3$

Use the field $\F_3[i]$ with $i^2=-1$. Each element has the form $u+vi$ for $u,v\in\F_3$, and every nonzero such element is invertible: multiply by $u-vi$ to obtain $u^2+v^2$, which is $1$ or $2$ modulo three if at least one coordinate is nonzero. Thus this model has nine elements.

Set $\alpha=1+i$. Successive squaring in characteristic three gives

$$
\begin{aligned}
\alpha^2&=1+2i+i^2=2i,\\
\alpha^4&=(2i)^2=4i^2=-4=-1,\\
\alpha^8&=(-1)^2=1.
\end{aligned}
$$

Its order divides eight but does not divide four, so it is eight by @[cyclic exponent arithmetic]cu:algebra:final-exam-prep:group-theory:s2-3:th:cyclic-exponents. Thus $\alpha$ generates all eight nonzero elements.

To obtain its matrix in the basis $(1,i)$, compute $\alpha\cdot1=1+i$ and $\alpha\cdot i=-1+i$. Their coordinates give the first and second columns. By (a), the matrix

$$
\boxed{\begin{pmatrix}1&-1\\1&1\end{pmatrix}\ \text{over }\F_3}
$$

has order eight and generates the embedded copy of $\F_9^\times$.
